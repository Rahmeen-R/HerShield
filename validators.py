"""HerShield CSV validation: reusable functions, preserving original rules."""
import math
from datetime import datetime


def validate_duplicates(data):
    record_offerids = {}
    invalid_ids = set()
    duplicate_invalid_records = []
    unique_records = []

    for records in data:
        if records["offer_id"] not in record_offerids.keys():
            record_offerids[records["offer_id"]] = 1
        else:
            record_offerids[records["offer_id"]] += 1

        if record_offerids[records["offer_id"]] > 1:
            invalid_ids.add(records["offer_id"])


    # Duplicate records counting

    no_of_duplicate_ids = len(invalid_ids)
    duplicate_records = 0

    for ids in invalid_ids:
        if ids in record_offerids.keys():
            records = record_offerids[ids]
            duplicate_records += records


    # ==========================================
    # SECTION 3: Duplicate Validation
    # ==========================================

    for records in data:
        records_data = records.copy()
        records_data["rejection_reason"] = []

        if records_data["offer_id"] in invalid_ids:
            records_data["rejection_reason"].append("duplicate_ids")
            duplicate_invalid_records.append(records_data)
        else:
            unique_records.append(records_data)
    return unique_records, duplicate_invalid_records, no_of_duplicate_ids


def validate_salary(unique_records):
    invalid_ids = set()
    for records in unique_records:

        salary_period = records["salary_period"]

        # Salary amount validation

        try:
            salary = float(records["salary_amount"])

            # Negative and zero salary validation

            if salary <= 0:
                invalid_ids.add(records["offer_id"])
                records["rejection_reason"].append("Negative or zero salary")

            # NaN validation

            elif math.isnan(salary):
                invalid_ids.add(records["offer_id"])
                records["rejection_reason"].append("Nan salary")

            # Infinity validation

            elif math.isinf(salary):
                invalid_ids.add(records["offer_id"])
                records["rejection_reason"].append("Infinite salary")

        # Exception handling

        except TypeError:
            invalid_ids.add(records["offer_id"])
            records["rejection_reason"].append("TypeError")

        except ValueError:
            invalid_ids.add(records["offer_id"])
            records["rejection_reason"].append("ValueError")

        # Salary period validation

        if (salary_period == "") or (
            salary_period != "HOURLY"
            and salary_period != "WEEKLY"
            and salary_period != "MONTHLY"
            and salary_period != "YEARLY"
        ):
            invalid_ids.add(records["offer_id"])
            records["rejection_reason"].append("Invalid salary period")
    return invalid_ids


def validate_fees(unique_records):
    fee_invalid_ids = set()
    for records in unique_records:

        try:
            Fees = float(records["application_fee"])
            if Fees < 0:
                fee_invalid_ids.add(records["offer_id"])
                records["rejection_reason"].append("Negative Fees")
            if math.isinf(Fees):
                fee_invalid_ids.add(records["offer_id"])
                records["rejection_reason"].append("Infinite Fees")
            if math.isnan(Fees):
                fee_invalid_ids.add(records["offer_id"])
                records["rejection_reason"].append("NaN Fees")



        except TypeError:
            fee_invalid_ids.add(records["offer_id"])
            records["rejection_reason"].append("TypeError for Fees")
        except ValueError:
            fee_invalid_ids.add(records["offer_id"])
            records["rejection_reason"].append("ValueError for Fees")
    return fee_invalid_ids


def validate_required_fields(unique_records):
    required_fields_empty= []


    for records in unique_records:
        if (records["offer_id"] is not None):
            offer_id = records["offer_id"].strip()

            if offer_id == "":
                records["rejection_reason"].append("Empty Offer ID")
                required_fields_empty.append(records)
        if (records["job_title"] is not None):
            job_title = records["job_title"].strip()
            if job_title == "":
                records["rejection_reason"].append("Empty Job Title")
                required_fields_empty.append(records)

        if (records["job_description"] is not None):
            job_description = records["job_description"].strip()
            if job_description == "":
                records["rejection_reason"].append("Empty Job Description")
                required_fields_empty.append(records)
        if (records["country"]) is not  None:
            country = records["country"].strip()
            if country == "":
                records["rejection_reason"].append("Empty country")
                required_fields_empty.append(records)

        if records["offer_id"] is None:
            records["rejection_reason"].append("Missing Offer ID")
            required_fields_empty.append(records)

        if records["job_title"] is None:
            records["rejection_reason"].append("Missing Job Title")
            required_fields_empty.append(records)
        if records["job_description"] is None:
            records["rejection_reason"].append("Missing Job Description")
            required_fields_empty.append(records)
        if records["country"] is None:
            records["rejection_reason"].append("Missing country")
            required_fields_empty.append(records)
    final_empty_fields_record = []
    empty_fields_ids = set()
    for records in required_fields_empty:
        if records not in final_empty_fields_record:
            empty_fields_ids.add(records["offer_id"])
            final_empty_fields_record.append(records)
    return empty_fields_ids, final_empty_fields_record


def validate_booleans(unique_records):
    invalid_bools_id = set()
    invalid_bools_records = []
    for records in unique_records:
        if records["interview_required"] is not None:
            interview_required = records["interview_required"].strip()
            if (interview_required != "True" and interview_required != "False") or( interview_required == ""):
                invalid_bools_records.append(records)
                records["rejection_reason"].append("Boolean Invalid in required_interview")
        if records["interview_required"] is None:
                invalid_bools_records.append(records)
                records["rejection_reason"].append("None value in required_interview")
        if records["passport_requested_early"] is not None:
            passport_requested_early = records["passport_requested_early"].strip()
            if (passport_requested_early != "True" and passport_requested_early != "False") or( passport_requested_early == ""):
                invalid_bools_records.append(records)
                records["rejection_reason"].append("Boolean Invalid in passport_requested_early")
        if records["passport_requested_early"] is None:
                invalid_bools_records.append(records)
                records["rejection_reason"].append("None value in passport_requested_early")
        if records["bank_details_requested_early"] is not None:
            bank_details_requested_early = records["bank_details_requested_early"].strip()
            if (bank_details_requested_early != "True" and bank_details_requested_early != "False") or(bank_details_requested_early == ""):
                invalid_bools_records.append(records)
                records["rejection_reason"].append("Boolean Invalid in bank_details_requested_early")
        if records["bank_details_requested_early"] is None:
                invalid_bools_records.append(records)
                records["rejection_reason"].append("None value in bank_details_requested_early")
        if records["urgency_detected"] is not None:
            urgency_detected = records["urgency_detected"].strip()
            if (urgency_detected != "True" and urgency_detected != "False") or(urgency_detected == ""):
                invalid_bools_records.append(records)
                records["rejection_reason"].append("Boolean Invalid in urgency_detected")
        if records["urgency_detected"] is None:
                invalid_bools_records.append(records)
                records["rejection_reason"].append("None value in urgency_detected")
    final_invalid_boolean_records = []
    for records in invalid_bools_records:
        invalid_bools_id.add(records["offer_id"])
        if records not in final_invalid_boolean_records:
            final_invalid_boolean_records.append(records)
    return invalid_bools_id, final_invalid_boolean_records


def validate_dates(unique_records):
    date_invalid_id = set()
    date_invalid_records = []
    for records in unique_records:
        current_date = datetime.now()
        try:
            if records["posted_date"] is not None:
                posted_date_strip = records["posted_date"].strip()
                if posted_date_strip == "":
                    date_invalid_records.append(records)
                    records["rejection_reason"].append("Empty Posted_date.")
                if posted_date_strip != "":
                    posted_date = datetime.strptime(posted_date_strip,"%Y-%m-%d")
                    if len(posted_date_strip) != 10 or posted_date_strip[4] != "-" or posted_date_strip[7] != "-":
                        date_invalid_records.append(records)
                        records["rejection_reason"].append("Invalid posted_date format.")
                    if posted_date > current_date:
                        date_invalid_records.append(records)
                        records["rejection_reason"].append("Future_date.")

            if records["posted_date"] is None:
                date_invalid_records.append(records)
                records["rejection_reason"].append("posted_date is None.")
        except ValueError:
            date_invalid_records.append(records)
            records["rejection_reason"].append("ValueError in posted_date.")
    final_date_invalids_records = []
    for records in date_invalid_records:
        date_invalid_id.add(records["offer_id"])
        if records not in final_date_invalids_records:
            final_date_invalids_records.append(records)
    return date_invalid_id, final_date_invalids_records


def validate_records(data):
    no_of_records = len(data)
    unique_records, duplicate_invalid_records, no_of_duplicate_ids = validate_duplicates(data)
    invalid_ids = validate_salary(unique_records)
    fee_invalid_ids = validate_fees(unique_records)
    empty_fields_ids, final_empty_fields_record = validate_required_fields(unique_records)
    invalid_bools_id, final_invalid_boolean_records = validate_booleans(unique_records)
    date_invalid_id, final_date_invalids_records = validate_dates(unique_records)
    valid_records = []
    salary_invalid_records = []
    fee_invalid_records = []
    duplicate_records = len(duplicate_invalid_records)
    total_empty_records = len(empty_fields_ids)
    total_date_invalids = len(date_invalid_id)

    for records in unique_records:
        if (records["offer_id"]  in invalid_ids)  :
            salary_invalid_records.append(records)
        if (records["offer_id"] in fee_invalid_ids):
            fee_invalid_records.append(records)
        if (records["offer_id"]) not in invalid_ids and records["offer_id"] not in fee_invalid_ids and records["offer_id"] not in empty_fields_ids and records["offer_id"] not in invalid_bools_id and records["offer_id"] not in date_invalid_id:
            valid_records.append(records)

    total_boolen_invalids = len(invalid_bools_id)




    count_fee_invalid_records = len(fee_invalid_records)

    final_invalid_records = duplicate_invalid_records + salary_invalid_records
    for records in fee_invalid_records:
        if records not in final_invalid_records:
            final_invalid_records.append(records)
    for records in final_empty_fields_record:
        if records not in final_invalid_records:
            final_invalid_records.append(records)
    for records in final_invalid_boolean_records:
        if records not in final_invalid_records:
            final_invalid_records.append(records)
    for records in final_date_invalids_records:
        if records not in final_invalid_records:
            final_invalid_records.append(records)
    no_of_salary_invalid = len(salary_invalid_records)
    no_of_unique_records = len(unique_records)
    no_of_valid_records = len(valid_records)
    no_of_final_invalid_records = len(final_invalid_records)
    verified_original_records = no_of_valid_records + no_of_final_invalid_records
    if verified_original_records == no_of_records:
        verified_status = "Verification Successfull"
    else:
        verified_status = "Verification Failed"

    summary = {
        "total_records": no_of_records,
        "duplicate_ids": no_of_duplicate_ids,
        "duplicate_records": duplicate_records,
        "unique_records": no_of_unique_records,
        "salary_invalid": no_of_salary_invalid,
        "fee_invalid": count_fee_invalid_records,
        "required_fields_invalid": total_empty_records,
        "boolean_invalid": total_boolen_invalids,
        "date_invalid": total_date_invalids,
        "invalid_records": no_of_final_invalid_records,
        "valid_records": no_of_valid_records,
        "verified_records": verified_original_records,
        "verification_status": verified_status,
    }
    return valid_records, final_invalid_records, summary


def print_summary(summary):
    print(f"""
    Total Original Records: {summary['total_records']}
    Total Duplicate IDs: {summary['duplicate_ids']}
    Total Duplicate Records: {summary['duplicate_records']}
    Total Empty Fields Records: {summary['required_fields_invalid']}
    Total Unique Records: {summary['unique_records']}
    Total Salary Invalid Records: {summary['salary_invalid']}
    Total Fee Invalid Records: {summary['fee_invalid']}
    Total Boolean Invalid Records: {summary['boolean_invalid']}
    Total Date Invalid Records: {summary['date_invalid']}
    Total Final Invalid Records: {summary['invalid_records']}
    Total Valid Records: {summary['valid_records']}
    Verified Original Records: {summary['verified_records']} = {summary['verification_status']}
    """)


if __name__ == "__main__":
    from data_loader import data

    valid_records, final_invalid_records, summary = validate_records(data)
    print_summary(summary)

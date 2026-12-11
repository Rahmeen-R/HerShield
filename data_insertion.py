from validators import validate_records
from data_loader import data
from database import engine_connection
from models import JobOffers
from datetime import datetime
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

records = validate_records(data)
sessions = engine_connection()

all_offers = []

if sessions is not None:

    with sessions[1]() as session1:

        try:
            # Existing offer IDs
            existing_ids = session1.scalars(
                select(JobOffers.offer_id)
            ).all()

            duplicate_count = 0

            for record in records[0]:

                # Prevent duplicate insertion
                if record["offer_id"] in existing_ids:
                    duplicate_count += 1
                    continue

                all_record = record.copy()
                all_record.pop("rejection_reason")

                # Numeric conversion
                all_record["salary_amount"] = float(
                    record["salary_amount"]
                )

                all_record["application_fee"] = float(
                    record["application_fee"]
                )

                # Boolean conversion
                all_record["interview_required"] = (
                    record["interview_required"].strip() == "True"
                )

                all_record["passport_requested_early"] = (
                    record["passport_requested_early"].strip() == "True"
                )

                all_record["bank_details_requested_early"] = (
                    record["bank_details_requested_early"].strip() == "True"
                )

                all_record["urgency_detected"] = (
                    record["urgency_detected"].strip() == "True"
                )

                # Date conversion
                all_record["posted_date"] = datetime.strptime(
                    record["posted_date"].strip(),
                    "%Y-%m-%d"
                ).date()

                # ORM object creation
                offer = JobOffers(**all_record)

                # Store ORM object
                all_offers.append(offer)

            # Bulk insertion
            session1.add_all(all_offers)
            session1.commit()

            print(f"Total valid records: {len(records[0])}")
            print(f"Successfully inserted: {len(all_offers)}")
            print(f"Existing records skipped: {duplicate_count}")

        except IntegrityError as error:
            session1.rollback()
            print("Integrity constraint violation.")
            print(error)

        except SQLAlchemyError as error:
            session1.rollback()
            print("Database operation failed.")
            print(error)

        except (ValueError, TypeError, KeyError) as error:
            session1.rollback()
            print("Data conversion failed.")
            print(error)

else:
    print("Database connection failed.")
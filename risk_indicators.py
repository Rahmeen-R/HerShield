from models import JobOffers,RiskIndicators
from sqlalchemy import create_engine,select,insert,update,delete
from sqlalchemy.exc import IntegrityError,SQLAlchemyError
from database import engine_connection
def data_retriever():
    try:
        session_loader =  engine_connection()
        if session_loader is None:
            print("Student cannot found.")
            return 
        with session_loader[1]() as session2:
            offers = select(JobOffers)
            result = session2.scalars(offers)
            all_offers = result.all()
            return all_offers
    except SQLAlchemyError as e:
        print("Database Error")
        print(e)
def risks_dict():
    risk_indicators = {
        1 : {
            "indicator_id" :1,
            "indicator_name" : "Missing Company Name",
            "risk_weight": 5,
            "description": "The job offer does not provide a company name.",
            "is_active": True                
            },
        2 : {
            "indicator_id":2,
            "indicator_name" : "Unrealistic Salary",
            "risk_weight": 7,
            "description": "The offered salary is unusually high for the advertised job role.",
            "is_active": True                
            },
        3 : {
            "indicator_id":3,
            "indicator_name" : "Upfront Application Fee",
            "risk_weight": 10,
            "description": "The recruiter requires payment during the application process.",
            "is_active": True                
            },
        4 : {
            "indicator_id":4,
            "indicator_name" : "No Interview Required",
            "risk_weight": 5,
            "description": "The job offer does not require an interview.",
            "is_active": True                
            },
        5 : {
            "indicator_id":5,
            "indicator_name" : "Personal Recruiter Email",
            "risk_weight": 3,
            "description": "The recruiter uses a personal email account instead of an official company email.",
            "is_active": True                
            },
        6 : {
            "indicator_id":6,
            "indicator_name" : "Private Residence Interview",
            "risk_weight": 9,
            "description": "The interview is scheduled at a private residential location.",
            "is_active": True                
            },
        7 : {
            "indicator_id":7,
            "indicator_name" : "Premature Passport Request",
            "risk_weight": 9,
            "description": "The recruiter requests passport details at an inappropriate early stage.",
            "is_active": True                
            },
        8 : {
            "indicator_id":8,
            "indicator_name" : "Premature Bank Details Request",
            "risk_weight": 10,
            "description": "The recruiter requests bank details at an inappropriate early stage.",
            "is_active": True                
            },
        9 : {
            "indicator_id":9,
            "indicator_name" : "Urgency Detected",
            "risk_weight": 6,
            "description": "The recruiter pressures the applicant to make an immediate decision.",
            "is_active": True                
            },
        10 : {
            "indicator_id":10,
            "indicator_name" : "Suspicious Website URL",
            "risk_weight": 8,
            "description": "The job offer contains a potentially suspicious website URL.",
            "is_active": True                
            }
    }
    return risk_indicators 
def risks_insertion():
    risks_list = []
    try:
        session_loader = engine_connection()

        if session_loader is None:
            print("Database connection failed.")
            return

        all_risks = risks_dict()

        with session_loader[1]() as session3:
            try:
                existing_ids = session3.scalars(
                    select(RiskIndicators.indicator_id)
                ).all()

                duplicate_count = 0

                for risk in all_risks.values():

                    if risk["indicator_id"] in existing_ids:
                        duplicate_count += 1
                        continue

                    inner_risk_dict = RiskIndicators(**risk)
                    risks_list.append(inner_risk_dict)

                session3.add_all(risks_list)
                session3.commit()

                print(f"Total risk indicators: {len(all_risks)}")
                print(f"Successfully inserted: {len(risks_list)}")
                print(f"Existing indicators skipped: {duplicate_count}")

            except SQLAlchemyError as e:
                session3.rollback()
                print("Transaction rollback")
                print(e)

    except SQLAlchemyError as e:
        print("Database Error")
        print(e)


def risks_detection():
    result_risk_detection = {}
    detected_offers =[]
    duplicate_detect = 0
    try:
        Session = engine_connection()

        if Session is None:
            print("Database connection failed.")
            return

        all_offers = data_retriever()

        if all_offers is None:
            return

        with Session[1]() as session4:

            risks_indicators = session4.scalars(
                select(RiskIndicators)
            ).all()

            for offer in all_offers:

                result_risk_detection[offer.offer_id] = []

                for risks_indicator in risks_indicators:

                    if risks_indicator.is_active == True:

                        # Risk 1: Missing Company Name
                        if risks_indicator.indicator_id == 1:

                            if offer.company_name is None or offer.company_name.strip() == "":

                                risks_detected = {
                                    "indicator_id": 1,
                                    "risk_weight": risks_indicator.risk_weight,
                                    "detection_reason": "Company name is missing or empty."
                                }

                                result_risk_detection[offer.offer_id].append(risks_detected)

                        # Risk 2: Unrealistic Salary
                        if risks_indicator.indicator_id == 2:

                            if offer.salary_amount is not None:
                                yearly_salary = 0

                                if offer.salary_period == "MONTHLY":
                                    yearly_salary = offer.salary_amount * 12

                                elif offer.salary_period == "YEARLY":
                                    yearly_salary = offer.salary_amount

                                elif offer.salary_period == "WEEKLY":
                                    yearly_salary = offer.salary_amount * 52

                                if yearly_salary > 100000:

                                    risks_detected = {
                                        "indicator_id": 2,
                                        "risk_weight": risks_indicator.risk_weight,

                                        "detection_reason": "Annual salary exceeds £100,000."
                                    }

                                    result_risk_detection[offer.offer_id].append(risks_detected)
                        if risks_indicator.indicator_id == 3:
                            if offer.application_fee > 0 :
                                risks_detected = {
                                "indicator_id": 3,
                                "risk_weight": risks_indicator.risk_weight,
                                "detection_reason": "An upfront application fee is required."
                            }
                                result_risk_detection[offer.offer_id].append(risks_detected)
                        if risks_indicator.indicator_id == 4:
                            if offer.interview_required == False:
                                risks_detected = {
                                "indicator_id": 4,
                                "risk_weight": risks_indicator.risk_weight,
                                "detection_reason": "No interview is required for this job offer."
                            }
                                result_risk_detection[offer.offer_id].append(risks_detected)
                        if risks_indicator.indicator_id == 5:
                            if offer.recruiter_email is not None:
                                if offer.recruiter_email.strip().lower().endswith(
                                    ("@gmail.com", "@yahoo.com", "@outlook.com", "@hotmail.com", "@gmail.example")
                                ):
                                    risks_detected = {
                                    "indicator_id": 5,
                                    "risk_weight": risks_indicator.risk_weight,
                                    "detection_reason": "The recruiter uses a personal email domain."
                                }
                                    result_risk_detection[offer.offer_id].append(risks_detected)
                        if risks_indicator.indicator_id == 6:
                            if offer.interview_location == "PRIVATE_RESIDENCE":
                                risks_detected = {
                                "indicator_id": 6,
                                "risk_weight": risks_indicator.risk_weight,
                                "detection_reason": "The interview is scheduled at a private residence."
                            }
                                result_risk_detection[offer.offer_id].append(risks_detected)
                        if risks_indicator.indicator_id == 7:
                            if offer.passport_requested_early == True:
                                risks_detected = {
                                "indicator_id": 7,
                                "risk_weight": risks_indicator.risk_weight,
                                "detection_reason": "Passport details have been requested prematurely."
                            }
                                result_risk_detection[offer.offer_id].append(risks_detected)
                        if risks_indicator.indicator_id == 8:
                            if offer.bank_details_requested_early == True:
                                risks_detected = {
                                "indicator_id": 8,
                                "risk_weight": risks_indicator.risk_weight,
                                "detection_reason": "Bank details have been requested prematurely."
                            }
                                result_risk_detection[offer.offer_id].append(risks_detected)
                        if risks_indicator.indicator_id == 9:
                            if offer.urgency_detected == True:
                                risks_detected = {
                                "indicator_id": 9,
                                "risk_weight": risks_indicator.risk_weight,
                                "detection_reason": "The recruiter is pressuring the applicant to make an immediate decision."
                            }
                                result_risk_detection[offer.offer_id].append(risks_detected)
                        if risks_indicator.indicator_id == 10:
                            if (offer.website_url is None
                                or offer.website_url.strip() == ""
                                or not offer.website_url.strip().lower().startswith("https://")
                                or offer.website_url.strip().lower().endswith(".invalid")
                            ):    
                                risks_detected = {
                                "indicator_id": 10,
                                "risk_weight": risks_indicator.risk_weight,
                                "detection_reason": "The website URL is missing or potentially suspicious."
                            }    
                                result_risk_detection[offer.offer_id].append(risks_detected)
                            
                        


                        

                        


        return result_risk_detection

    except SQLAlchemyError as e:
        print("Database Error")
        print(e)

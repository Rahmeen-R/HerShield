from models import JobOffers
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select
from database import engine_connection
def get_all_offers():
    offers_list = []
    try:
        engine = engine_connection()
        if engine is None:
            return
        with engine[1]() as session:
            try:
                task1 = select(JobOffers)
                result = session.scalars(task1).all()
                for offers in result:
                    offers_data = {}
                    
                    offers_data["offer_id"] = offers.offer_id
                    offers_data["salary_amount"] = offers.salary_amount
                    offers_data["application_fee"] = offers.application_fee
                    offers_data["interview_required"] = offers.interview_required
                    offers_data["passport_requested_early"] = offers.passport_requested_early
                    offers_data["bank_details_requested_early"] = offers.bank_details_requested_early
                    offers_data["urgency_detected"] = offers.urgency_detected
                    offers_data["posted_date"] = offers.posted_date
                    offers_list.append(offers_data)
                return offers_list
            except SQLAlchemyError as e:
                print("Connection Error")
                print(e)
    except SQLAlchemyError as e:
        print("Database error")
        print(e)
def get_offer_by_id(offer_id : str):
    offer_by_id = {}
    if not isinstance(offer_id,str) or offer_id == "":
        return False
    try:
        engine = engine_connection()
        if engine is None:
            return 
        with engine[1]() as session:
            try:
                task2 = select(JobOffers).where(JobOffers.offer_id == offer_id)
                result = session.scalars(task2).all()
                for offer in result:
                    if offer.offer_id == offer_id:
                        offer_by_id["offer_id"] = offer.offer_id
                        offer_by_id["salary_amount"] = offer.salary_amount
                        offer_by_id["application_fee"] = offer.application_fee
                        offer_by_id["interview_required"] = offer.interview_required
                        offer_by_id["passport_requested_early"] = offer.passport_requested_early
                        offer_by_id["bank_details_requested_early"] = offer.bank_details_requested_early
                        offer_by_id["urgency_detected"] = offer.urgency_detected
                        offer_by_id["posted_date"] = offer.posted_date
                        return offer_by_id
                return False
            except SQLAlchemyError as e:
                print("connection error")
                print(e)
    except SQLAlchemyError as e:
        print("Database error")
        print(e)



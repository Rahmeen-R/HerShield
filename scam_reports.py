from database import engine_connection
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from models import JobOffers, ScamReports
from datetime import date
def verify_offer(offer_id):
    if offer_id == "" or offer_id == None:
        return False
    try:
        session = engine_connection()
        if session is None:
            return
        with session[1]() as session_maker:
            try:
                task1 = select(JobOffers.offer_id)
                result = session_maker.execute(task1).all()
                if result == []:
                    return False
                for data in result:
                    if data.offer_id == offer_id:
                        print("offer_id matches")
                        return True
                return False
                        
                       
            except SQLAlchemyError as e:
                print("DataBase Error")
                print(e)
                return 
    except SQLAlchemyError as e:
        print("DataBase Error")
        print(e)
        return
def validate_report(
    offer_id: str,
    report_description: str,
    reporter_email: str | None,
    is_anonymous: bool
):
    # Input type validation
    if not isinstance(offer_id, str):
        return False

    if not isinstance(report_description, str):
        return False

    if not isinstance(is_anonymous, bool):
        return False

    # Offer ID validation
    if offer_id.strip() == "":
        return False

    offer_ver = verify_offer(offer_id)

    if offer_ver == False:
        return False

    if offer_ver == None:
        return None

    # Description validation
    report_desc = report_description.strip()

    if report_desc == "":
        return False

    # Anonymous and non-anonymous validation
    if is_anonymous == False:

        if not isinstance(reporter_email, str):
            return False

        rep_email = reporter_email.strip()

        if rep_email == "":
            return False

    else:
        rep_email = None

    # Email format validation
    if rep_email != None:

        count_email = rep_email.count("@")
        count_emaildot = rep_email.count(".")

        if count_email != 1 or count_emaildot == 0:
            return False

        index = rep_email.index("@")

        domain = rep_email[index + 1:]
        user = rep_email[0:index]

        if domain == "" or user == "":
            return False

        if (
            domain.startswith(".")
            or domain.endswith(".")
            or ".." in domain
            or "." not in domain
        ):
            return False

        for char in rep_email:
            if char.isspace():
                return False

    return {
        "offer_id": offer_id,
        "report_description": report_desc,
        "reporter_email": rep_email,
        "is_anonymous": is_anonymous
    }
def gen_scam_report(offer_id: str,
    report_description: str,
    reporter_email: str | None,
    is_anonymous: bool):
    validate_data = validate_report(offer_id,
        report_description,
        reporter_email,
        is_anonymous)
    if validate_data is None:
        return None
    if validate_data == False:
        return False
    validate_data["report_date"] = date.today()
    validate_data["report_status"] = "PENDING"
    return validate_data  
def insert_report(offer_id : str,
        report_description : str,
        reporter_email: str | None ,
        is_anonymous : bool):
    validate_data = gen_scam_report(offer_id,
        report_description,
        reporter_email,
        is_anonymous)
    if validate_data ==  None:
        return None
    if validate_data == False:
        return False
    try:
        engine = engine_connection()
        if engine is None:
            return
        with engine[1]() as connection:
            try:
                task1 = ScamReports(**validate_data)
                connection.add(task1)
                connection.commit()
                return task1.report_id
            except SQLAlchemyError as e:
                connection.rollback()
                print("Database Error")
                print(e)
    except SQLAlchemyError as e:
        print("Database Error")
        print(e)
def get_scam_reports():
    scam_reports = []
    try:
        engine = engine_connection()
        if engine is None:
            return
        with engine[1]() as session:
            try:
                task2 = select(ScamReports)
                result = session.execute(task2).scalars().all()
                for data in result:
                    scam_repo = {}
                    
                    scam_repo["report_id"] = data.report_id
                    scam_repo["offer_id"] = data.offer_id
                    scam_repo["report_description"] = data.report_description
                    scam_repo["is_anonymous"] = data.is_anonymous
                    scam_repo["report_date"] = data.report_date
                    scam_repo["report_status"] = data.report_status
                    scam_reports.append(scam_repo)
                return scam_reports
            except SQLAlchemyError as e:
                print("Database error")
                print(e)


    except SQLAlchemyError as e:
        print("Database Error")
        print(e)
def get_reports_by_offer(offer_id : str):
    reports_data = []
    if  not isinstance(offer_id,str) or offer_id == "":
        return False
    validate_data = verify_offer(offer_id)
    if validate_data == None:
        return 
    if validate_data == False:
        return False
    try:
        engine = engine_connection()
        if engine is None:
            return
        with engine[1]() as session:
            try:
                task3 = select(ScamReports).where(ScamReports.offer_id == offer_id)
                result = session.scalars(task3).all()
                for data in result:
                    repo = {}
                    repo["report_id"] = data.report_id
                    repo["offer_id"] = data.offer_id
                    repo["report_description"] = data.report_description
                    repo["is_anonymous"] = data.is_anonymous
                    repo["report_date"] = data.report_date
                    repo["report_status"] = data.report_status
                    reports_data.append(repo)
                return reports_data
            except SQLAlchemyError as e:
                print("Database error")
                print(e)
    except SQLAlchemyError as e:
        print("Database error")
        print(e)



        


# if __name__ == "__main__":
#     print(get_scam_reports())
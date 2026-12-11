from database import engine_connection
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from risk_indicators import risks_detection
from models import JobOffers,DetectedRisks,RiskAnalyses
from datetime import date
def risk_analysis(detected_risks):
    risks_weights = {}
    for offer_id,details in detected_risks.items():
        risks_weights[offer_id] = []
        if details != []:
            for items in details:
                risks_weights[offer_id].append(items["risk_weight"])

        
    return risks_weights
def score_calculation( offers_weights):
    total_weights_score = {}
    for offer_id, details in offers_weights.items():
        total_weights_score[offer_id] = sum(details)
    return total_weights_score
def critical_risk(weights):
    critical_risk_detected = {}
    for offer_id,details in weights.items():
        critical_risk_detected[offer_id] = {}
        if details == []:
            critical_risk_detected[offer_id]["critical_risk"] = False
            
        else:
            status = False
            for weight in details:
                if weight > 7:
                    status = True
                    critical_risk_detected[offer_id]["critical_risk"] = True
                if status == False:
                    critical_risk_detected[offer_id]["critical_risk"] = False


    return critical_risk_detected
def risk_level_classification(critical_risk_detected,total_scores):
    risk_levels = {}
    for offer_id,detail in critical_risk_detected.items():
        
        risk_levels[offer_id] = {}
        if detail["critical_risk"] == True:
            risk_levels[offer_id]["risk_level"] = "HIGH"
        else:
            if (total_scores[offer_id] >= 0) and (total_scores[offer_id] <= 21):
                risk_levels[offer_id]["risk_level"] = "LOW"
            elif (total_scores[offer_id] >=22) and (total_scores[offer_id] <= 35):
                risk_levels[offer_id]["risk_level"] = "MEDIUM"
            else:
                risk_levels[offer_id]["risk_level"] = "HIGH"
    return risk_levels
def risk_indicator_count(detected_risks):
    count_risks = {}
    for offer_id,details in detected_risks.items():
        if len(details) == 0:
            count_risks[offer_id] = 0
        else:
            count_risks[offer_id] = len(details)
    return count_risks
def safety_recommendations(risk_levels):
  
    recommendations = {}
    for offer_id,details in risk_levels.items():
        recommendations[offer_id] = {}
        if details["risk_level"] == "LOW":
            recommendations[offer_id]["safety_recommendations"] = "Proceed with caution. Verify the employer's identity, company details and job offer before sharing personal information. A low risk score does not guarantee safety."
        elif details["risk_level"] == "MEDIUM":
            recommendations[offer_id]["safety_recommendations"] = "Further investigation is required. Verify the company's legitimacy, recruiter credentials and identified risk indicators before accepting the job offer. Avoid sharing sensitive personal or financial information until verification is complete."
        else:
            recommendations[offer_id]["safety_recommendations"] = "Do not proceed with the job offer until the identified risks have been independently investigated and resolved. Do not make any payments or share passport details, bank information or other sensitive documents. Avoid attending interviews at unverified or unsafe locations. Report suspected fraudulent activity to the relevant authorities."
    return recommendations
def analysis_report(total_weight_score, critical_risk_present, risk_level ,total_indicators,safety_recommendation ):
    analyses_date = date.today()
    report_analyses = {}
    for offer_id,details in total_weight_score.items():
        report_analyses[offer_id] = {}
        if offer_id in total_weight_score.keys():
            report_analyses[offer_id]["offer_id"] = offer_id
            report_analyses[offer_id]["total_risk_score"] = details
        if offer_id in risk_level.keys():
            report_analyses[offer_id]["risk_level"] = risk_level[offer_id]["risk_level"]
        if offer_id in critical_risk_present.keys():
            report_analyses[offer_id]["critical_risk_detected"] = critical_risk_present[offer_id]["critical_risk"]
        if offer_id in total_indicators.keys():
            report_analyses[offer_id]["total_indicators_detected"] = total_indicators[offer_id]
        if offer_id in safety_recommendation.keys():
            report_analyses[offer_id]["safety_recommendations"] = safety_recommendation[offer_id]["safety_recommendations"]

        report_analyses[offer_id]["analyses_date"] = analyses_date

    return report_analyses
def generate_report(detected_risks):
    

    risk_weights = risk_analysis(detected_risks)

    total_scores = score_calculation(risk_weights)

    critical_risks = critical_risk(risk_weights)

    risk_levels = risk_level_classification(
        critical_risks, total_scores
    )

    total_indicators = risk_indicator_count(detected_risks)

    recommendations = safety_recommendations(risk_levels)

    final_report = analysis_report(
        total_scores,
        critical_risks,
        risk_levels,
        total_indicators,
        recommendations
    )

    return final_report
def risk_analysis_insertion(final_report,session):
    
    if session is None:
        return

    if final_report is None:
        return

    duplicate = 0
    inserted = 0

        
    data = select(
                    RiskAnalyses.offer_id,
                    RiskAnalyses.analyses_date
                )

    result = session.execute(data).all()

    for records in final_report:
        duplicate_found = False

        for items in result:
            if (
                final_report[records]["offer_id"] == items.offer_id
                and final_report[records]["analyses_date"] == items.analyses_date
                ):
                duplicate_found = True
                break

        if duplicate_found:
            duplicate += 1
        else:
            all_records = RiskAnalyses(
                            **final_report[records]
                        )
            session.add(all_records)
            inserted += 1
    return {
        "total_reports": len(final_report),
        "inserted": inserted,
        "duplicates": duplicate
    }        

                


       
   
def detected_risks_insertion(final_report,risks_detected,session_maker):
    detected_risk_records = []


    if session_maker is None:
        return

    if risks_detected is None:
        return

    if final_report is None:
        return

    duplicate = 0
    inserted = 0

     
    task1 = select(
                    RiskAnalyses.analyses_id,
                    RiskAnalyses.offer_id,
                    RiskAnalyses.analyses_date
                )

    analyses_data = session_maker.execute(task1).all()

    for items in analyses_data:
        for risks in risks_detected:

            if items.offer_id == risks and risks in final_report:

                if items.analyses_date == final_report[risks]["analyses_date"]:

                    for dic in risks_detected[risks]:

                        detected_risk_record_dic = {}

                        detected_risk_record_dic["analyses_id"] = items.analyses_id

                        detected_risk_record_dic["indicator_id"] = dic["indicator_id"]

                        detected_risk_record_dic["applied_risk_weight"] = dic["risk_weight"]

                        detected_risk_record_dic["detection_reason"] = dic["detection_reason"]

                        detected_risk_records.append(
                        detected_risk_record_dic
                                    )

                # Retrieve existing detected risks

    task2 = select(
                    DetectedRisks.analyses_id,
                    DetectedRisks.indicator_id
                )

    task3 = session_maker.execute(task2).all()

                # Duplicate checking and insertion

    for risk_data in detected_risk_records:

        duplicate_found = False

        for task_data in task3:

            if (
                task_data.analyses_id == risk_data["analyses_id"]
                and task_data.indicator_id == risk_data["indicator_id"]
                ):
                duplicate_found = True
                break

        if duplicate_found:
            duplicate += 1

        else:
            task4 = DetectedRisks(**risk_data)
            session_maker.add(task4)
            inserted += 1
    return {
        "total_detected_risks": len(detected_risk_records),
        "inserted": inserted,
        "duplicates": duplicate
    }
def get_risk_analysis(offer_id:str):
    if not isinstance(offer_id,str) or offer_id == "":
        return False
    try:
        engine = engine_connection()
        if engine is None:
            return
        with engine[1]() as session:
            try:
                task7 = select(RiskAnalyses).where(RiskAnalyses.offer_id == offer_id).order_by(RiskAnalyses.analyses_date.desc(),RiskAnalyses.analyses_id.desc()).limit(1)
                result = session.scalars(task7).all()
                for data in result:
                    risks = {}
                    if data.offer_id == offer_id:

                        risks["analyses_id"] = data.analyses_id
                        risks["offer_id"] = data.offer_id
                        risks["total_risk_score"] = data.total_risk_score
                        risks["risk_level"] = data.risk_level
                        risks["critical_risk_detected"] = data.critical_risk_detected
                        risks["total_indicators_detected"] = data.total_indicators_detected
                        risks["safety_recommendations"] = data.safety_recommendations
                        risks["analyses_date"] = data.analyses_date
                        
                        return risks
                return False
            except SQLAlchemyError as e:
                print("Connection Error")
                print(e)
    except SQLAlchemyError as e:
        print("Database Error")
        print(e)
def get_detected_risks(offer_id: str):
    risk_analysis = get_risk_analysis(offer_id)

    if risk_analysis is None:
        return None

    if risk_analysis is False:
        return False

    latest_analysis_id = risk_analysis["analyses_id"]
    detected_risks = []

    try:
        engine = engine_connection()

        if engine is None:
            return None

        with engine[1]() as session:
            task = select(DetectedRisks).where(
                DetectedRisks.analyses_id == latest_analysis_id
            )

            result = session.scalars(task).all()

            for data in result:
                risks = {}

                risks["analyses_id"] = data.analyses_id
                risks["indicator_id"] = data.indicator_id
                risks["applied_risk_weight"] = data.applied_risk_weight
                risks["detection_reason"] = data.detection_reason

                detected_risks.append(risks)

            return detected_risks

    except SQLAlchemyError as e:
        print("Database Error")
        print(e)
        return None
def session_loader(final_report,data):
    try:
        session = engine_connection()
        if session is not None:
            
            with session[1]() as connection:
                try:
                    result_analyses = risk_analysis_insertion(final_report,connection)
                    connection.flush()
                    result_detection = detected_risks_insertion(final_report,data,connection)
                    connection.commit()
                    return result_analyses,result_detection
                except SQLAlchemyError as e:
                    connection.rollback()
                    print("Database Error")
                    print(e)
    except SQLAlchemyError as e:
        print("Database Error")
        print(e)

 


if __name__ == "__main__":
    data = risks_detection()
    if data is not  None:
        final_report = generate_report(data)
        if final_report is not None:
            result = session_loader(final_report,data)
            print(result)







    
            



                
                   
                
                    
                
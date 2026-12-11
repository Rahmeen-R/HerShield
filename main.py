from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from job_offers import get_all_offers, get_offer_by_id
from scam_reports import insert_report,get_scam_reports,get_reports_by_offer
from risk_analysis import get_risk_analysis,get_detected_risks
app = FastAPI(
    title="HerShield API",
    description="Job Scam Detection and Risk Analysis System",
    version="1.0.0"
)
class ScamReportRequest(BaseModel):
    offer_id: str
    report_description: str
    reporter_email: str | None = None
    is_anonymous: bool
@app.get("/")
def home():
    welcome = {
        "message" : "Welcome to HerShield API",
        "status": "active",
        "version": "1.0.0"
    }
    return welcome
@app.post("/reports", status_code=201)
def submit_report(report: ScamReportRequest):
    insertion = insert_report(report.offer_id,report.report_description,report.reporter_email,report.is_anonymous)
    if insertion is None:
        raise HTTPException(
            status_code = 500,
            detail = "Database Error"
        )
    if insertion is False:
        raise HTTPException(
            status_code = 400,
            detail = "Invalid Scam report data."
        )
    return {
        "message" : "Scam report submitted successfully",
        "report_id" : insertion,
        "status": "PENDING"
    }
@app.get("/reports")
def retrieve_reports():
    reports = get_scam_reports()
    if reports is None:
        raise HTTPException(
            status_code = 500,
            detail = "Database Error"
        )
    return reports
@app.get("/reports/{offer_id}")
def retrieve_reports_by_offer(offer_id:str):
    reports_by_offer = get_reports_by_offer(offer_id)
    if reports_by_offer is None:
        raise HTTPException(
            status_code = 500,
            detail = "Database Error"
        )
    if reports_by_offer is False:
        raise HTTPException(
            status_code = 404,
            detail = "Job offer not found."
        )
    return reports_by_offer
@app.get("/offers")
def retrieve_offers():
    all_offers = get_all_offers()
    if all_offers is None:
        raise HTTPException(
            status_code = 500,
            detail = "Database Error"
        )
    return all_offers
@app.get("/offers/{offer_id}")
def retrieve_offer_by_id(offer_id:str):
    offer_by_id = get_offer_by_id(offer_id)
    if offer_by_id is None:
        raise HTTPException(
            status_code = 500,
            detail = "Database Error"
        )
    if offer_by_id is False:
        raise HTTPException(
            status_code = 404,
            detail = "job offer not found"
        )
    return offer_by_id
@app.get("/analysis/{offer_id}")
def retrieve_risk_analysis(offer_id:str):
    risk_analysis = get_risk_analysis(offer_id)
    if risk_analysis is None:
        raise HTTPException(
            status_code = 500,
            detail = "Database error"
        )
    if risk_analysis is False:
        raise HTTPException(
            status_code = 404,
            detail = "Risk analysis not found"
        )
    return risk_analysis
@app.get("/risks/{offer_id}")
def retrieve_detected_risks(offer_id: str):
    detected_risks = get_detected_risks(offer_id)

    if detected_risks is None:
        raise HTTPException(
            status_code=500,
            detail="Database Error"
        )

    if detected_risks is False:
        raise HTTPException(
            status_code=404,
            detail="Risk analysis not found"
        )

    return detected_risks

          




    

from decimal import Decimal
from datetime import date
from sqlalchemy import ForeignKey,String,Integer,Boolean,Text,Numeric,Date,CheckConstraint,UniqueConstraint
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column,relationship
class Base(DeclarativeBase):
    pass
class JobOffers(Base):
    __tablename__ = "job_offers"
    offer_id : Mapped[str] = mapped_column(String(20),primary_key = True)
    company_name : Mapped[str] = mapped_column(String(150),nullable = True)
    job_title :Mapped[str] = mapped_column(String(150), nullable = False)
    job_description :Mapped[str] = mapped_column(Text,nullable = False)
    salary_amount : Mapped[Decimal] = mapped_column(Numeric(12,2))
    salary_period : Mapped[str] = mapped_column(String(10),nullable = False)
    application_fee : Mapped[Decimal] = mapped_column(Numeric(10,2))
    interview_required : Mapped[bool] = mapped_column(Boolean,nullable = False)
    interview_location : Mapped[str] = mapped_column(String(100),nullable = True)
    recruiter_email : Mapped[str] = mapped_column(String(255),nullable = True)
    passport_requested_early : Mapped[bool] = mapped_column(Boolean,default = False)
    bank_details_requested_early : Mapped[bool] = mapped_column(Boolean,default = False)
    urgency_detected : Mapped[bool] = mapped_column(Boolean,default = False)
    website_url : Mapped[str] = mapped_column(String(500),nullable =True)
    country : Mapped[str] = mapped_column(String(100),nullable =False)
    posted_date : Mapped[date] = mapped_column(Date,nullable = False)
    __table_args__ = (
                CheckConstraint("salary_amount > 0"),
                CheckConstraint("application_fee >= 0"),
                CheckConstraint("salary_period IN ('HOURLY' ,'MONTHLY' , 'YEARLY' , 'WEEKLY')")
            )
    analyses : Mapped[list["RiskAnalyses"]] = relationship(
                            back_populates = "offers"
                        ) 
    scams : Mapped[list["ScamReports"]] = relationship(
                            back_populates = "offer_jobs"
                        )
class RiskIndicators(Base):
    __tablename__ = "risk_indicators"
    indicator_id : Mapped[int] = mapped_column(Integer,primary_key = True,autoincrement = True)
    indicator_name : Mapped[str] = mapped_column(String(150),nullable = False,unique = True)
    description : Mapped[str] = mapped_column(Text,nullable = False)
    risk_weight :Mapped[int] = mapped_column(Integer,nullable = False)
    is_active : Mapped[bool] = mapped_column(Boolean,default = True)
    risk_detected_ind : Mapped[list["DetectedRisks"]] = relationship(
    back_populates = "risk_indicators"
            )
    __table_args__ = (
                CheckConstraint("risk_weight Between 1 AND 10"),
            )
            
class RiskAnalyses(Base):
    __tablename__ = "risk_analyses"
    analyses_id :Mapped[int] = mapped_column(Integer, primary_key = True,autoincrement = True)
    offer_id : Mapped[str] = mapped_column(String(20),ForeignKey("job_offers.offer_id"),nullable = False)
    total_risk_score : Mapped[int] = mapped_column(Integer,nullable = False)
    risk_level : Mapped[str] = mapped_column(String(10),nullable=False)
    critical_risk_detected :Mapped[bool] = mapped_column(Boolean,default = False)
    total_indicators_detected :Mapped[int] = mapped_column(Integer,nullable = False)
    safety_recommendations : Mapped[str] = mapped_column(Text,nullable = False)
    analyses_date : Mapped[date] = mapped_column(Date,nullable = False)
    __table_args__ = (
                CheckConstraint("total_risk_score Between 0 and 72"),
                CheckConstraint("total_indicators_detected Between 0 and 10"),
                CheckConstraint("risk_level in('LOW','MEDIUM','HIGH')")
            )
    risk_detected : Mapped[list["DetectedRisks"]] = relationship(
                back_populates = "analyses_detect_risk"
            )
    offers : Mapped[JobOffers] = relationship(
                back_populates = "analyses"
            )
class DetectedRisks(Base):
    __tablename__ = "detected_risks"
    detected_risk_id : Mapped[int] = mapped_column(Integer,primary_key = True,autoincrement = True)
    analyses_id : Mapped[int] = mapped_column(Integer,ForeignKey("risk_analyses.analyses_id"),nullable = False)
    indicator_id :Mapped[int] = mapped_column(Integer,ForeignKey("risk_indicators.indicator_id"),nullable = False)
    applied_risk_weight : Mapped[int] = mapped_column(nullable = False)
    detection_reason :Mapped[str] = mapped_column(Text,nullable = False)
    __table_args__ = (
                CheckConstraint("applied_risk_weight Between 1 and 10"),
                 UniqueConstraint("analyses_id","indicator_id")
            )
    risk_indicators : Mapped[RiskIndicators] = relationship(
                back_populates = "risk_detected_ind"
            )
    analyses_detect_risk : Mapped[RiskAnalyses] = relationship(
                back_populates = "risk_detected"
            )
          
class ScamReports(Base):
    __tablename__ = "scam_reports"
    report_id : Mapped[int]	 = mapped_column(Integer,primary_key = True, autoincrement = True)
    offer_id : Mapped[str] = mapped_column(String(20),ForeignKey("job_offers.offer_id"),nullable = False)
    report_description : Mapped[str] = mapped_column(Text,nullable = False)
    reporter_email : Mapped[str] = mapped_column(String(255),nullable = True)
    is_anonymous : Mapped[bool]	= mapped_column(Boolean,default = True,nullable = False)
    report_date	:Mapped[date] = mapped_column(Date,nullable = False)
    report_status : Mapped[str] = 	mapped_column(String(20),default =  "PENDING",nullable = False)
    investigation_notes:Mapped[str] = 	mapped_column(Text,nullable = True)
    resolved_date  : Mapped[date] = mapped_column(Date,nullable = True)
    __table_args__= (
                CheckConstraint("report_status in('PENDING','UNDER_REVIEW','CONFIRMED','DISMISSED')"),
                CheckConstraint("resolved_date >= report_date"),
                CheckConstraint("is_anonymous = False or reporter_email is  null")
            )
    offer_jobs : Mapped[JobOffers] = relationship(
                back_populates = "scams"
            )
 


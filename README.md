# HerShield – Job Scam Detection and Risk Analysis System

## Project Overview

HerShield is a rule-based backend system designed to help job seekers identify potentially fraudulent job offers, assess recruitment-related risks, and submit suspicious job offer reports.

The system provides explainable risk assessments and actionable safety recommendations to support informed decision-making.

## Key Features

- CSV data ingestion and validation
- MySQL database integration
- Automated detection of 10 recruitment risk indicators
- Weighted risk scoring system
- LOW, MEDIUM and HIGH risk classification
- Critical risk override mechanism
- Personalised safety recommendations based on risk level
- Anonymous and non-anonymous scam reporting
- Historical risk analysis storage
- Latest risk analysis retrieval
- REST API with interactive Swagger documentation
- Database exception handling and transaction management

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API development |
| MySQL | Relational database |
| SQLAlchemy | ORM and database operations |
| PyMySQL | Database connectivity |
| Pydantic | API request validation |
| Uvicorn | ASGI server |
| Swagger UI | Interactive API testing |

## Risk Assessment System

HerShield evaluates job offers against predefined risk indicators, including:

- Missing company information
- Unrealistic salary
- Upfront application fees
- Missing interview requirements
- Personal recruiter email addresses
- Unsafe interview locations
- Early passport requests
- Early bank detail requests
- Urgency and pressure tactics
- Suspicious URLs

### Risk Classification

| Risk score | Risk level |
|---|---|
| 0–21 | LOW |
| 22–35 | MEDIUM |
| 36–72 | HIGH |

Any detected indicator with a weight greater than 7 automatically classifies the job offer as HIGH risk, regardless of its total score.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| POST | `/reports` | Submit a scam report |
| GET | `/reports` | Retrieve scam reports |
| GET | `/reports/{offer_id}` | Retrieve reports for a specific offer |
| GET | `/offers` | Retrieve job offers |
| GET | `/offers/{offer_id}` | Retrieve a specific job offer |
| GET | `/analysis/{offer_id}` | Retrieve the latest risk analysis |
| GET | `/risks/{offer_id}` | Retrieve detected risk indicators |

## Testing

All eight API endpoints have passed basic successful-response testing through Swagger UI.

Additional tests confirmed:

- Successful scam report submission
- Correct offer-specific filtering
- Reporter email exclusion from retrieval responses
- Invalid offer ID handling
- Risk score and indicator weight consistency
- Critical risk classification

## Running the Application

Install the required dependencies:

`pip install -r requirements.txt`

Configure the MySQL database connection and populate the required database tables.

Start the FastAPI server:

`uvicorn main:app --port 8002`

Access Swagger documentation:

http://127.0.0.1:8002/docs

## Current Limitations

- The system uses rule-based detection rather than machine learning.
- Risk assessments are based on previously stored job offer data.
- Community reports require independent verification.
- Comprehensive edge-case, transaction rollback and security testing remain future work.
- This prototype is intended for demonstration and educational purposes.

A low risk score does not guarantee that a job offer is legitimate.

## Future Enhancements

- Machine learning-based fraud detection
- Interactive analytics dashboard
- Real-time job offer assessment
- User authentication and authorisation
- Report moderation and investigation
- Advanced risk analytics

## Developer

**Rahmeen Rajpoot**

GitHub: [Rahmeen-R](https://github.com/Rahmeen-R)

## Project Status

Version 1.0.0 — Functional Backend MVP

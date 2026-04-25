from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
class ROIRequest(BaseModel):
    investment_amount: float
    annual_return: float
    period_years: int
    property_type: str

class EMIRequest(BaseModel):
    loan_amount: float
    interest_rate: float
    tenure_years: int

@app.get("/ok")
def get_info():
  return {"ok":"server is stated"}

@app.post("/emi")
def emi_cal(data: EMIRequest):
  p = data.loan_amount
  r = data.interest_rate / 12 / 100
  n = data.tenure_years * 12

  emi = (p * r * (1 + r) ** n) / ((1 + r) ** n - 1)
  total_payment = emi * n
  total_interest = total_payment - p

  return {
    "monthly_emi": round(emi, 2),
    "total_payment": round(total_payment, 2),
    "total_interest":round(total_interest, 2)
    }
    
@app.post("/roi")
def roi_cal(data: ROIRequest):
  p = data.investment_amount
  r = data.annual_return / 100
  n = data.period_years
  future_value = p * (1 + r) ** n
  total_profit = future_value - p
  total_return_percent = (total_profit / p) * 100
  return {
  "future_value": round(future_value, 2),
  "total_profit": round(total_profit, 2),
  "total_return_percent": round(total_return_percent, 2),
  "property_type": data.property_type
    
  }
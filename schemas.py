from pydantic import BaseModel, HttpUrl
from typing import Dict, Optional, Any


# ---------- Request Schema ----------

class ScanRequest(BaseModel):
    url: HttpUrl


# ---------- Scanner Result ----------

class ScanResult(BaseModel):
    https: bool
    status: Optional[int]
    headers: Dict[str, Any]
    error: Optional[str] = None


# ---------- AI Analysis Result ----------

class AIRiskAnalysis(BaseModel):
    risk_level: str          # Low / Medium / High
    issues: list[str]
    recommendations: list[str]
    summary: Optional[str] = None


# ---------- Final API Response ----------

class ScanResponse(BaseModel):
    scan: ScanResult
    analysis: AIRiskAnalysis

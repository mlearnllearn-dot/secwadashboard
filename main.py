from fastapi import FastAPI
from schemas import ScanRequest, ScanResponse
from scanner import scan_website
from ai_risk import analyze_risk
from fastapi.middleware.cors import CORSMiddleware

origins = [
    "http://localhost:4200",   # Angular dev server
    "http://127.0.0.1:4200",   # optional alternative
    # Add production URL(s) here
]


app = FastAPI(title="Website Security Risk Assessment API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/scan", response_model=ScanResponse)
def scan(request: ScanRequest):
    scan_result = scan_website(str(request.url))
    ai_result = analyze_risk(scan_result)

    return {
        "scan": scan_result,
        "analysis": ai_result
    }

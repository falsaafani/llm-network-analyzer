from fastapi import APIRouter, File, UploadFile

from services.packet_parser import parse_pcap
from services.llm_client import analyze_traffic

router = APIRouter()


@router.post("/analyze")
async def analyze_pcap(file: UploadFile = File(...)):
    """Upload a PCAP file and return LLM-powered analysis."""
    contents = await file.read()
    parsed = parse_pcap(contents)
    analysis = analyze_traffic(parsed)
    return {"filename": file.filename, "analysis": analysis}

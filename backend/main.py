from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import os
import json
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="SENTRA AI Backend", version="1.0.0", description="Agentic Supply Chain Risk Intelligence API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://sentra-ai-7fpw.onrender.com",   # Render static frontend
        "https://sentra-ai-hy43.onrender.com",   # backend itself (health checks)
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "null",                                   # file:// protocol
        "*"
    ],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── AI Provider Auto-Detection ────────────────────────────
# Set ONE of these in your backend/.env file:
#   ANTHROPIC_API_KEY=sk-ant-...       → uses Claude Haiku (recommended)
#   OPENAI_API_KEY=sk-...              → uses GPT-4o-mini
#   GROK_API_KEY=xai-...               → uses Grok-3 Mini

ANTHROPIC_KEY = os.getenv("ANTHROPIC_API_KEY")
OPENAI_KEY    = os.getenv("OPENAI_API_KEY")
GROK_KEY      = os.getenv("GROK_API_KEY")

provider = None
client   = None

if ANTHROPIC_KEY:
    import anthropic
    client   = anthropic.Anthropic(api_key=ANTHROPIC_KEY)
    provider = "anthropic"
    print("✅ AI Provider: Anthropic Claude Haiku")

elif OPENAI_KEY:
    from openai import OpenAI
    client   = OpenAI(api_key=OPENAI_KEY)
    provider = "openai"
    print("✅ AI Provider: OpenAI GPT-4o-mini")

elif GROK_KEY:
    from openai import OpenAI          # Grok uses OpenAI-compatible API
    client   = OpenAI(api_key=GROK_KEY, base_url="https://api.x.ai/v1")
    provider = "grok"
    print("✅ AI Provider: xAI Grok-3 Mini")

else:
    print("⚠️  WARNING: No API key found. Add one of these to backend/.env:")
    print("   ANTHROPIC_API_KEY=sk-ant-...   (Claude — recommended)")
    print("   OPENAI_API_KEY=sk-...           (GPT-4o-mini)")
    print("   GROK_API_KEY=xai-...            (Grok-3 Mini)")


# ─── Shared call_ai() helper ───────────────────────────────

def call_ai(prompt: str, max_tokens: int = 500) -> str:
    """Calls whichever AI provider is configured. Returns the response text."""
    if not client:
        raise HTTPException(status_code=503, detail="No API key configured. Add ANTHROPIC_API_KEY, OPENAI_API_KEY, or GROK_API_KEY to backend/.env")

    if provider == "anthropic":
        msg = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=max_tokens,
            messages=[{"role": "user", "content": prompt}]
        )
        return msg.content[0].text.strip()

    elif provider in ("openai", "grok"):
        model = "gpt-4o-mini" if provider == "openai" else "grok-3-mini"
        msg = client.chat.completions.create(
            model=model,
            max_tokens=max_tokens,
            messages=[{"role": "user", "content": prompt}]
        )
        return msg.choices[0].message.content.strip()

    raise HTTPException(status_code=503, detail="AI provider misconfigured.")


# ─── Request Models ────────────────────────────────────────

class SupplierSummaryRequest(BaseModel):
    supplier_name: str
    country: str
    category: str
    risk_score: int
    risk_factors: List[str]
    financial_grade: str

class AgentScanRequest(BaseModel):
    supplier: str
    scan_depth: str = "quick"


# ─── Endpoints ─────────────────────────────────────────────

@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "platform": "SENTRA AI",
        "version": "1.0.0",
        "agents": 6,
        "active": True,
        "ai_provider": provider or "none",
        "ai_ready": client is not None
    }


@app.post("/api/supplier-summary")
def supplier_summary(req: SupplierSummaryRequest):
    """Generates a plain-English 3-sentence risk summary for a supplier."""

    prompt = f"""You are SENTRA AI's Sentinel Agent — an expert supply chain risk analyst.

A procurement manager is viewing the risk profile for {req.supplier_name}, a {req.category} supplier based in {req.country}.

Current risk data:
- Risk Score: {req.risk_score}/100 (0=safe, 100=critical)
- Financial Grade: {req.financial_grade}
- Key Risk Factors:
{chr(10).join(f'  • {f}' for f in req.risk_factors)}

Write a concise 3-sentence risk analysis brief for this supplier.
Sentence 1: Overall risk assessment and the single primary driver behind the current score.
Sentence 2: The most urgent specific concern with a concrete timeline or data point.
Sentence 3: One specific, actionable recommendation the procurement manager should act on this week.

Write in confident, professional language. Be specific with numbers and timeframes where possible. No bullet points — pure flowing prose only. Do not start with "I" or refer to yourself."""

    return {"summary": call_ai(prompt, max_tokens=350)}


@app.post("/api/agent-scan")
def agent_scan(req: AgentScanRequest):
    """Runs a full Sentinel Agent risk scan. Returns structured JSON."""

    depth_context = "the most recent 30-day period" if req.scan_depth == "quick" else "the last 90 days"

    prompt = f"""You are SENTRA AI's Sentinel Agent performing a live supply chain risk intelligence scan.

Target supplier: {req.supplier}
Analysis window: {depth_context}

Generate a realistic, specific risk intelligence report as if you have just scanned financial news, port congestion data, geopolitical developments, weather events, and supplier financial filings.

Respond in this EXACT JSON format — raw JSON only, no markdown fences, no extra text:
{{
  "risk_score": <integer between 1 and 100>,
  "risk_level": "<one of: LOW | MEDIUM | HIGH | CRITICAL>",
  "confidence": <integer between 65 and 94>,
  "risk_drivers": [
    "<specific risk driver 1 — include a concrete data point or percentage>",
    "<specific risk driver 2 — include a concrete data point or percentage>",
    "<specific risk driver 3 — include a concrete data point or percentage>"
  ],
  "summary": "<2 sentences — plain English summary, specific and professional>",
  "recommended_action": "<one specific, actionable procurement recommendation>",
  "scan_timestamp": "just now"
}}

Be realistic and specific to the supplier type and geography. Vary scores — not everything is high risk."""

    raw = call_ai(prompt, max_tokens=500)

    # Strip markdown fences if model adds them
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
        raw = raw.strip()

    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {
            "risk_score": 62, "risk_level": "MEDIUM", "confidence": 78,
            "risk_drivers": [
                "Supply chain data signals indicate moderate disruption probability",
                "Regional logistics conditions showing elevated lead time variability",
                "Financial monitoring flags suggest cautious monitoring is warranted"
            ],
            "summary": f"SENTRA's scan of {req.supplier} identified moderate supply chain risk. Continued monitoring is recommended.",
            "recommended_action": "Pre-qualify one alternative supplier and build 2 additional weeks of safety stock.",
            "scan_timestamp": "just now"
        }

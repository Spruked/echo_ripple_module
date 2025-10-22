# echo_ripple/test.api.py
from __future__ import annotations
from fastapi import FastAPI, Query
from typing import Dict, Any
import uvicorn

from generate_ripple import EchoRipple
from vault_navigator import VaultNavigator
from ethics_overlay import EthicsOverlay

app = FastAPI(
    title="EchoRipple Test API",
    version="1.0",
    description="API interface for running and inspecting EchoRipple reflections, vaults, and ethical overlays."
)

# Global components
navigator = VaultNavigator(base_dir="vaults")
overlay = EthicsOverlay()
ripple = EchoRipple(session_id="api_session")


# ------------------------------------------------------
# System Initialization
# ------------------------------------------------------
@app.on_event("startup")
def startup_event():
    try:
        navigator.initialize()
        print("✅ VaultNavigator initialized via API.")
    except Exception as e:
        print(f"⚠️ Failed to initialize navigator: {e}")


# ------------------------------------------------------
# 1️⃣ Root Endpoint
# ------------------------------------------------------
@app.get("/")
def root() -> Dict[str, Any]:
    return {
        "message": "EchoRipple API Online",
        "available_endpoints": [
            "/vaults",
            "/vaults/summary",
            "/ripple/run",
            "/ethics/evaluate"
        ]
    }


# ------------------------------------------------------
# 2️⃣ Vault Endpoints
# ------------------------------------------------------
@app.get("/vaults")
def list_vaults() -> Dict[str, Any]:
    """List all loaded vaults."""
    return {"loaded_vaults": navigator.list_vaults()}


@app.get("/vaults/summary")
def vault_summary() -> Dict[str, Any]:
    """Return a compact manifest summary."""
    return navigator.get_manifest_summary()


@app.get("/vaults/{name}")
def get_vault(name: str) -> Dict[str, Any]:
    """Retrieve full JSON content of a specific vault."""
    return navigator.get_vault(name)


# ------------------------------------------------------
# 3️⃣ Ethics Evaluation Endpoint
# ------------------------------------------------------
@app.post("/ethics/evaluate")
def evaluate_ethics(
    extent: int = Query(3, ge=1, le=10),
    intensity: float = Query(0.7, ge=0.0, le=1.0),
    certainty: float = Query(0.6, ge=0.0, le=1.0),
    harmful_intent: bool = False
) -> Dict[str, Any]:
    """Evaluate a single verdict through EthicsOverlay."""
    verdict = {
        "extent": extent,
        "intensity": intensity,
        "certainty": certainty,
        "harmful_intent": harmful_intent
    }
    result = overlay.assess_ethics(verdict)
    return {"input": verdict, "result": result}


# ------------------------------------------------------
# 4️⃣ Ripple Simulation Endpoint
# ------------------------------------------------------
@app.post("/ripple/run")
def run_ripple(cycles: int = Query(5, ge=1, le=25)) -> Dict[str, Any]:
    """Run a short EchoRipple reflection cycle and return summary."""
    ripple.run(cycles=cycles)
    return {
        "message": f"Completed {cycles} cycles.",
        "summary": ripple.overlay.summary(),
        "trace_summary": ripple.trace.summarize()
    }


# ------------------------------------------------------
# 🔍 Healthcheck Endpoint
# ------------------------------------------------------
@app.get("/health")
def health() -> Dict[str, Any]:
    return {"status": "ok", "vaults_loaded": len(navigator.list_vaults())}


# ------------------------------------------------------
# Entry Point
# ------------------------------------------------------
if __name__ == "__main__":
    uvicorn.run("test.api:app", host="0.0.0.0", port=8088, reload=True)

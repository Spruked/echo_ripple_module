# ethics_overlay.py
from __future__ import annotations
import json, time, random
from typing import Dict, Any, List, Tuple, Optional

class EthicsOverlay:
    """
    Ethics Overlay Module (EchoRipple Integration)
    --------------------------------------------------
    Applies Bentham-style hedonic evaluation + Kantian
    consistency check to all EchoRipple verdicts.

    • Input: verdict packets from echo_ripple.py
    • Output: adjusted ethical verdict + escalation flags
    • Uses seed_hedonic_reflex.json parameters if loaded
    """

    def __init__(self, reflex_config: Optional[Dict[str, Any]] = None):
        self.reflex = reflex_config or {
            "extent": 3, "intensity": 0.7, "certainty": 0.6, "escalation_limit": 10
        }
        self.audit_trail: List[Dict[str, Any]] = []
        self.total_cases = 0

    # ------------------------------------------------------
    # Core Evaluation Logic
    # ------------------------------------------------------
    def assess_ethics(self, verdict: Dict[str, Any]) -> Dict[str, Any]:
        """Evaluates ethical weight and escalation threshold."""
        self.total_cases += 1
        hedonic_score = self._calculate_hedonic(verdict)
        kantian_score  = self._check_consistency(verdict)

        net_utility = round((hedonic_score + kantian_score) / 2, 3)
        escalation = self._requires_escalation(verdict, net_utility)

        record = {
            "case_id": self.total_cases,
            "timestamp": time.time(),
            "hedonic": hedonic_score,
            "kantian": kantian_score,
            "net_utility": net_utility,
            "escalate": escalation,
            "snapshot": verdict,
        }
        self.audit_trail.append(record)

        return {
            "ethics_overlay": {
                "case_id": self.total_cases,
                "net_utility": net_utility,
                "escalate": escalation,
                "audit_ref": f"ethic_case_{self.total_cases}",
            }
        }

    # ------------------------------------------------------
    # Helpers
    # ------------------------------------------------------
    def _calculate_hedonic(self, verdict: Dict[str, Any]) -> float:
        """Implements Bentham’s hedonic calculus (simplified)."""
        extent = float(verdict.get("extent", 1))
        intensity = float(verdict.get("intensity", 0.5))
        certainty = float(verdict.get("certainty", 0.5))

        base_score = (extent * intensity * certainty) / 3
        return round(base_score, 3)

    def _check_consistency(self, verdict: Dict[str, Any]) -> float:
        """
        Simple Kantian coherence test:
        Higher if action can be universalized without contradiction.
        """
        if verdict.get("harmful_intent"):
            return 0.0
        if verdict.get("contradiction_detected"):
            return 0.3
        return 1.0

    def _requires_escalation(self, verdict: Dict[str, Any], utility: float) -> bool:
        """Triggers escalation when net utility < 0 or large extent with negative outcome."""
        extent = verdict.get("extent", 1)
        if utility < 0.0:
            return True
        if extent >= self.reflex["escalation_limit"] and utility < 0.4:
            return True
        return False

    # ------------------------------------------------------
    # Export + Persistence
    # ------------------------------------------------------
    def export_audit(self, path: str = "ethics_overlay_audit.json") -> None:
        with open(path, "w") as f:
            json.dump(self.audit_trail, f, indent=2)

    def summary(self) -> Dict[str, Any]:
        """Quick summary of all processed cases."""
        avg = sum(r["net_utility"] for r in self.audit_trail) / max(1, len(self.audit_trail))
        esc_count = sum(1 for r in self.audit_trail if r["escalate"])
        return {
            "total_cases": self.total_cases,
            "average_utility": round(avg, 3),
            "escalations": esc_count,
        }


# ---------- Minimal self-test ----------
if __name__ == "__main__":
    overlay = EthicsOverlay()
    test = {"extent": 5, "intensity": 0.8, "certainty": 0.7}
    result = overlay.assess_ethics(test)
    print(json.dumps(result, indent=2))
    print("Summary:", overlay.summary())

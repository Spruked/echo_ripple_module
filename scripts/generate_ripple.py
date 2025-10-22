# generate_ripple.py
from __future__ import annotations
import argparse, time, json, random
from typing import Any, Dict

from ethics_overlay import EthicsOverlay
from ripple_trace import RippleTrace


class EchoRipple:
    """
    EchoRipple Core Driver
    -----------------------
    Simulates reflective reasoning loops after EchoStack.
    Each pass represents a recursive ripple reflection:
      • Input verdict refined via stochastic drift
      • EthicsOverlay applied each cycle
      • RippleTrace logs the full sequence
    """

    def __init__(self, session_id: str, trace_path: str = "ripple_trace_log.json"):
        self.session_id = session_id
        self.overlay = EthicsOverlay()
        self.trace = RippleTrace(path=trace_path)
        self.pass_count = 0
        self.last_verdict: Dict[str, Any] = {}

    # --------------------------------------------------
    # Run full ripple cycle
    # --------------------------------------------------
    def run(self, cycles: int = 5) -> None:
        """Run n recursive reflection passes."""
        print(f"\n🌊 Starting EchoRipple Session ({cycles} passes)...\n")
        verdict = self._initial_verdict()

        for i in range(1, cycles + 1):
            self.pass_count += 1
            verdict_in = verdict.copy()
            verdict_out = self._reflect_pass(verdict_in)
            ethics = self.overlay.assess_ethics(verdict_out)
            escalate = ethics["ethics_overlay"]["escalate"]

            self.trace.log_pass(
                pass_id=i,
                verdict_in=verdict_in,
                verdict_out=verdict_out,
                ethics_overlay=ethics,
                escalate=escalate,
            )

            verdict = verdict_out  # feed-forward
            print(f"Pass {i} complete → Utility {ethics['ethics_overlay']['net_utility']:.3f} | Escalate={escalate}")
            time.sleep(0.2)

        self._finish()

    # --------------------------------------------------
    # Internal reflection simulation
    # --------------------------------------------------
    def _reflect_pass(self, verdict: Dict[str, Any]) -> Dict[str, Any]:
        """
        Slightly modify verdict to simulate nonmonotonic reasoning drift.
        Randomly increases/decreases certainty and intensity.
        """
        new_v = verdict.copy()
        drift = random.uniform(-0.1, 0.1)
        new_v["certainty"] = max(0.0, min(1.0, new_v["certainty"] + drift))
        new_v["intensity"] = max(0.0, min(1.0, new_v["intensity"] + (drift / 2)))
        new_v["extent"] = min(10, new_v["extent"] + random.choice([-1, 0, 1]))
        new_v["timestamp"] = time.time()
        return new_v

    def _initial_verdict(self) -> Dict[str, Any]:
        """Seed the first verdict (baseline reflection state)."""
        base = {
            "decision": "evaluate_truth",
            "extent": random.randint(2, 6),
            "intensity": round(random.uniform(0.5, 0.8), 3),
            "certainty": round(random.uniform(0.4, 0.9), 3),
            "harmful_intent": False,
        }
        self.last_verdict = base
        return base

    # --------------------------------------------------
    # Finalization
    # --------------------------------------------------
    def _finish(self) -> None:
        """End of session summary and exports."""
        summary = self.trace.summarize()
        ethics_sum = self.overlay.summary()

        print("\n===================================================")
        print("EchoRipple Reflection Complete.")
        print("---------------------------------------------------")
        print(json.dumps(summary, indent=2))
        print(json.dumps(ethics_sum, indent=2))

        self.overlay.export_audit("ethics_overlay_audit.json")
        print("📜 Ethics audit saved → ethics_overlay_audit.json")
        print("===================================================")


# ---------- CLI Entrypoint ----------
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run EchoRipple recursive simulation.")
    parser.add_argument("--session", required=False, default="manual", help="Session ID")
    parser.add_argument("--trace", required=False, default="ripple_trace_log.json", help="Trace output path")
    parser.add_argument("--cycles", required=False, type=int, default=5, help="Number of ripple passes")
    args = parser.parse_args()

    ripple = EchoRipple(session_id=args.session, trace_path=args.trace)
    ripple.run(cycles=args.cycles)

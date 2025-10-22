# ripple_trace.py
from __future__ import annotations
import json, time, uuid
from typing import Any, Dict, List, Optional


class RippleTrace:
    """
    Ripple Trace Logger (EchoRipple Companion)
    -------------------------------------------
    Tracks every reflection cycle through EchoRipple.
    • Each pass stored as an immutable trace packet.
    • Records verdicts, ethics overlay input/output, and escalation flags.
    • Trace IDs persist through harmonizer for replay and drift analysis.
    """

    def __init__(self, auto_persist: bool = True, path: str = "ripple_trace_log.json"):
        self.path = path
        self.auto_persist = auto_persist
        self.traces: List[Dict[str, Any]] = []
        self.session_id = f"ripple_session_{uuid.uuid4().hex[:8]}"

    # ------------------------------------------------------
    # Core Logging
    # ------------------------------------------------------
    def log_pass(
        self,
        pass_id: int,
        verdict_in: Dict[str, Any],
        verdict_out: Dict[str, Any],
        ethics_overlay: Optional[Dict[str, Any]] = None,
        escalate: bool = False,
    ) -> None:
        """Store a complete trace packet for this pass."""
        packet = {
            "session": self.session_id,
            "pass_id": pass_id,
            "timestamp": time.time(),
            "verdict_in": verdict_in,
            "verdict_out": verdict_out,
            "ethics_overlay": ethics_overlay or {},
            "escalate": escalate,
        }
        self.traces.append(packet)
        if self.auto_persist:
            self._persist()

    # ------------------------------------------------------
    # Utilities
    # ------------------------------------------------------
    def _persist(self) -> None:
        """Write current traces to JSON file."""
        try:
            with open(self.path, "w") as f:
                json.dump(self.traces, f, indent=2)
        except Exception as e:
            print(f"[RippleTrace] ⚠️ Failed to persist trace: {e}")

    def summarize(self) -> Dict[str, Any]:
        """Return summary statistics for the session."""
        total = len(self.traces)
        escalations = sum(1 for t in self.traces if t.get("escalate"))
        return {
            "session_id": self.session_id,
            "total_passes": total,
            "escalations": escalations,
            "trace_file": self.path,
        }

    def export(self, out_path: Optional[str] = None) -> None:
        """Manual export if auto_persist is disabled."""
        p = out_path or self.path
        with open(p, "w") as f:
            json.dump(self.traces, f, indent=2)

    def replay(self, limit: Optional[int] = None) -> None:
        """Replay trace events chronologically."""
        count = 0
        for t in self.traces:
            print(f"\n[PASS {t['pass_id']}] Escalate={t['escalate']}")
            print(f"Input:  {t['verdict_in']}")
            print(f"Output: {t['verdict_out']}")
            if t["ethics_overlay"]:
                print(f"Ethics: {t['ethics_overlay']}")
            count += 1
            if limit and count >= limit:
                break


# ---------- Minimal self-test ----------
if __name__ == "__main__":
    trace = RippleTrace()
    v_in = {"decision": "approve", "certainty": 0.7}
    v_out = {"decision": "approve", "certainty": 0.9}
    ethics = {"net_utility": 0.85, "escalate": False}

    trace.log_pass(1, v_in, v_out, ethics)
    print(json.dumps(trace.summarize(), indent=2))
    trace.replay()

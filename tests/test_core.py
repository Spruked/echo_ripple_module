# echo_ripple/test_core.py
from __future__ import annotations
import json
from pathlib import Path
from typing import Dict, Any

from vault_navigator import VaultNavigator
from ethics_overlay import EthicsOverlay
from generate_ripple import EchoRipple
from .ripple_trace import RippleTrace  # Changed to relative import


class EchoRippleCoreTest:
    """
    EchoRippleCoreTest
    ------------------
    Unified diagnostic suite for EchoRipple.
    • Validates vault structure and integrity
    • Runs ethics overlay sanity tests
    • Executes a short ripple reflection loop
    • Prints a consolidated system report
    """

    def __init__(self, base_dir: str = "vaults"):
        self.base_dir = base_dir
        self.navigator = VaultNavigator(base_dir=base_dir)
        self.overlay = EthicsOverlay()
        self.trace = RippleTrace(path="test_ripple_trace.json")
        self.ripple = EchoRipple(session_id="core_test_session", trace_path="test_ripple_trace.json")

    # ------------------------------------------------------
    # Step 1: Vault Validation
    # ------------------------------------------------------
    def test_vaults(self) -> Dict[str, Any]:
        print("\n[1] 🔍 Validating Vaults...")
        self.navigator.initialize()
        integrity = self.navigator.verify_integrity()
        print(f"✅ Vault integrity: {integrity['verified']}")
        return integrity

    # ------------------------------------------------------
    # Step 2: Ethics Overlay Sanity Test
    # ------------------------------------------------------
    def test_ethics_overlay(self) -> Dict[str, Any]:
        print("\n[2] ⚖️  Testing EthicsOverlay...")
        test_input = {"extent": 5, "intensity": 0.8, "certainty": 0.6}
        result = self.overlay.assess_ethics(test_input)
        print(json.dumps(result, indent=2))
        return result

    # ------------------------------------------------------
    # Step 3: Ripple Simulation Test
    # ------------------------------------------------------
    def test_ripple_run(self) -> Dict[str, Any]:
        print("\n[3] 🌊 Running short EchoRipple reflection (3 passes)...")
        self.ripple.run(cycles=3)
        trace_sum = self.ripple.trace.summarize()
        print(f"Trace summary: {json.dumps(trace_sum, indent=2)}")
        return trace_sum

    # ------------------------------------------------------
    # Step 4: Final System Summary
    # ------------------------------------------------------
    def system_summary(self) -> Dict[str, Any]:
        summary = {
            "vaults_loaded": len(self.navigator.list_vaults()),
            "axioms_total": len(self.navigator.get_axioms()),
            "ethics_cases": len(self.overlay.audit_trail),
            "trace_passes": len(self.ripple.trace.traces),
        }
        print("\n[4] 🧭 System Summary")
        print(json.dumps(summary, indent=2))
        return summary

    # ------------------------------------------------------
    # Orchestrator
    # ------------------------------------------------------
    def run_all(self) -> None:
        """Runs all diagnostic tests sequentially."""
        print("===================================================")
        print("🧪 EchoRipple Core Diagnostic Suite")
        print("===================================================")
        self.test_vaults()
        self.test_ethics_overlay()
        self.test_ripple_run()
        self.system_summary()
        print("\n✅ All core tests completed successfully.")
        print("===================================================")


# ---------- CLI Entrypoint ----------
if __name__ == "__main__":
    test = EchoRippleCoreTest(base_dir="vaults")
    test.run_all()

    # Export quick snapshot summary
    Path("core_test_summary.json").write_text(
        json.dumps(test.system_summary(), indent=2),
        encoding="utf-8"
    )
    print("📜 Core test summary saved → core_test_summary.json")

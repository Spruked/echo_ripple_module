# echo_ripple/test_modules.py
from __future__ import annotations
import json
import traceback
from pathlib import Path
from typing import Dict, Any

from ethics_overlay import EthicsOverlay
from ripple_trace import RippleTrace
from vault_navigator import VaultNavigator
from init_seed_vault import EchoRippleSeedVault
from generate_ripple import EchoRipple


class ModuleTester:
    """
    ModuleTester
    -------------
    Runs isolated tests on each EchoRipple component module.
    Verifies correct instantiation, data flow, and file persistence.
    """

    def __init__(self, base_dir: str = "vaults"):
        self.base_dir = base_dir
        self.results: Dict[str, Any] = {}
        self.errors: Dict[str, str] = {}

    # ------------------------------------------------------
    # Core Test Runner
    # ------------------------------------------------------
    def run_all(self) -> None:
        print("===================================================")
        print("🧩 EchoRipple Component Test Suite")
        print("===================================================")

        self._run_test("EthicsOverlay", self.test_ethics_overlay)
        self._run_test("RippleTrace", self.test_ripple_trace)
        self._run_test("VaultNavigator", self.test_vault_navigator)
        self._run_test("SeedVaultLoader", self.test_seed_vault_loader)
        self._run_test("GenerateRipple", self.test_generate_ripple)

        print("---------------------------------------------------")
        print("✅ Completed module diagnostics.")
        print("===================================================")

        Path("module_test_summary.json").write_text(
            json.dumps({"results": self.results, "errors": self.errors}, indent=2),
            encoding="utf-8"
        )
        print("📜 Saved → module_test_summary.json")

    # ------------------------------------------------------
    # 1️⃣ Ethics Overlay Test
    # ------------------------------------------------------
    def test_ethics_overlay(self) -> Dict[str, Any]:
        overlay = EthicsOverlay()
        verdict = {"extent": 4, "intensity": 0.8, "certainty": 0.7}
        result = overlay.assess_ethics(verdict)
        summary = overlay.summary()
        return {"result": result, "summary": summary}

    # ------------------------------------------------------
    # 2️⃣ Ripple Trace Test
    # ------------------------------------------------------
    def test_ripple_trace(self) -> Dict[str, Any]:
        trace = RippleTrace(path="test_trace_output.json")
        trace.log_pass(1, {"in": "a"}, {"out": "b"}, {"utility": 0.9}, escalate=False)
        trace.export("test_trace_export.json")
        return trace.summarize()

    # ------------------------------------------------------
    # 3️⃣ Vault Navigator Test
    # ------------------------------------------------------
    def test_vault_navigator(self) -> Dict[str, Any]:
        nav = VaultNavigator(base_dir=self.base_dir)
        nav.initialize()
        integrity = nav.verify_integrity()
        return {"loaded_vaults": nav.list_vaults(), "integrity": integrity}

    # ------------------------------------------------------
    # 4️⃣ Seed Vault Loader Test
    # ------------------------------------------------------
    def test_seed_vault_loader(self) -> Dict[str, Any]:
        loader = EchoRippleSeedVault(base_dir=self.base_dir)
        loader.initialize()
        return loader.summary()

    # ------------------------------------------------------
    # 5️⃣ Generate Ripple Test
    # ------------------------------------------------------
    def test_generate_ripple(self) -> Dict[str, Any]:
        ripple = EchoRipple(session_id="module_test_session")
        ripple.run(cycles=2)
        return {"overlay_summary": ripple.overlay.summary(), "trace_summary": ripple.trace.summarize()}

    # ------------------------------------------------------
    # Helper
    # ------------------------------------------------------
    def _run_test(self, name: str, func) -> None:
        try:
            print(f"▶ Running {name}...")
            self.results[name] = func()
            print(f"✅ {name} passed.\n")
        except Exception as e:
            err = traceback.format_exc()
            self.errors[name] = str(e)
            print(f"❌ {name} failed.\n{err}\n")


# ---------- CLI Entrypoint ----------
if __name__ == "__main__":
    tester = ModuleTester(base_dir="vaults")
    tester.run_all()

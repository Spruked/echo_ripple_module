# echo_ripple/init_seed_vault.py
from __future__ import annotations
import json, os
from typing import Dict, Any


class EchoRippleSeedVault:
    """
    EchoRippleSeedVault
    -------------------
    Internal vault initializer for the EchoRipple module.
    Loads minimal philosophical & logical seed data used
    for ethical and reflective reasoning passes.
    
    - Expected vault files: seed_kant.json, seed_locke.json, etc.
    - Auto-merges all axioms + learning principles.
    - Read-only (immutable once loaded).
    """

    def __init__(self, base_dir: str = "vaults"):
        self.base_dir = base_dir
        self.vaults: Dict[str, Dict[str, Any]] = {}
        self.unified_axioms: Dict[str, Any] = {"axioms": [], "learning_principles": []}
        self._initialized = False

    # ------------------------------------------------------
    # Initialization
    # ------------------------------------------------------
    def initialize(self) -> None:
        """Load all seed vault JSON files inside echo_ripple/vaults/."""
        if self._initialized:
            return
        if not os.path.isdir(self.base_dir):
            print(f"⚠️ Seed vault directory not found: {self.base_dir}")
            return

        for f in os.listdir(self.base_dir):
            if f.startswith("seed_") and f.endswith(".json"):
                path = os.path.join(self.base_dir, f)
                try:
                    with open(path, "r", encoding="utf-8") as file:
                        data = json.load(file)
                        key = data.get("vault_name") or f.replace(".json", "")
                        self.vaults[key] = data
                        self._merge(data)
                except Exception as e:
                    print(f"⚠️ Failed to load {f}: {e}")
        self._initialized = True
        print(f"✅ EchoRipple seed vaults loaded: {len(self.vaults)}")

    # ------------------------------------------------------
    # Internal Helpers
    # ------------------------------------------------------
    def _merge(self, vault_data: Dict[str, Any]) -> None:
        """Merge axioms and learning principles into unified set."""
        axioms = vault_data.get("core_concepts", [])
        learn = vault_data.get("learning_principles", [])
        self.unified_axioms["axioms"].extend(axioms)
        self.unified_axioms["learning_principles"].extend(learn)

    # ------------------------------------------------------
    # Accessors
    # ------------------------------------------------------
    def get_axioms(self) -> list[Dict[str, Any]]:
        """Return all loaded axioms (core_concepts)."""
        return self.unified_axioms["axioms"]

    def get_principles(self) -> list[str]:
        """Return all loaded learning principles."""
        return self.unified_axioms["learning_principles"]

    def get_vault(self, name: str) -> Dict[str, Any]:
        """Access a specific vault by name."""
        return self.vaults.get(name, {})

    def summary(self) -> Dict[str, Any]:
        """Compact summary for diagnostics."""
        return {
            "total_vaults": len(self.vaults),
            "axioms_loaded": len(self.unified_axioms["axioms"]),
            "principles_loaded": len(self.unified_axioms["learning_principles"]),
            "dir": self.base_dir,
        }


# ---------- Minimal Self-Test ----------
if __name__ == "__main__":
    vault = EchoRippleSeedVault(base_dir="vaults")
    vault.initialize()
    print(vault.summary())
    print(f"Example principle: {vault.get_principles()[:2]}")

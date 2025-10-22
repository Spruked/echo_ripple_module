"""
Vault Logic Module (ICS-V2 Compliant)
Handles vault operations, referencing the immutable core.
"""
from caleon_core_immutable import get_caleon_core_immutable

class VaultLogic:
    def __init__(self):
        self.immutable_core = get_caleon_core_immutable()
        self.vaults = {}

    def register_vault(self, vault_id, vault_data):
        self.vaults[vault_id] = {
            'data': vault_data,
            'core_ref': self.immutable_core['core_sequence_id']
        }
        return self.vaults[vault_id]

    def get_vault(self, vault_id):
        return self.vaults.get(vault_id)

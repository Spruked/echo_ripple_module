"""
Memory Matrix Module (ICS-V2 Compliant)
Implements memory storage and retrieval, referencing the immutable core.
"""
from caleon_core_immutable import get_caleon_core_immutable

class MemoryMatrix:
	def __init__(self):
		self.immutable_core = get_caleon_core_immutable()
		self.memory = {}

	def store(self, key, value):
		self.memory[key] = {
			'value': value,
			'core_ref': self.immutable_core['core_sequence_id']
		}
		return self.memory[key]

	def retrieve(self, key):
		return self.memory.get(key)

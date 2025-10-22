"""
Glyph Trace Module (ICS-V2 Compliant)
Implements glyph trace logic for auditability and traceability.
"""
from caleon_core_immutable import get_caleon_core_immutable

class GlyphTrace:
    def __init__(self):
        self.immutable_core = get_caleon_core_immutable()
        self.traces = []

    def record_glyph(self, glyph_id, metadata):
        trace = {
            'glyph_id': glyph_id,
            'metadata': metadata,
            'core_ref': self.immutable_core['core_sequence_id']
        }
        self.traces.append(trace)
        return trace

    def get_traces(self):
        return self.traces

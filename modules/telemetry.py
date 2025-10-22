"""
Telemetry Module (ICS-V2 Compliant)
Handles telemetry events and reporting for system observability.
"""
from caleon_core_immutable import get_caleon_core_immutable

class Telemetry:
    def __init__(self):
        self.immutable_core = get_caleon_core_immutable()
        self.events = []

    def log_event(self, event_type, details):
        event = {
            'event_type': event_type,
            'details': details,
            'core_ref': self.immutable_core['core_sequence_id']
        }
        self.events.append(event)
        return event

    def get_events(self):
        return self.events

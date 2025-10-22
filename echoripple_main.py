# main.py
"""
EchoRipple Test Entrypoint
Author: Bryan A. Spruk
Version: 1.0.0
Purpose: Minimal execution harness for ICS-V2 EchoRipple
"""

import asyncio
import json
from echoripple import create_echoripple


async def run_test():
    """Run a single deterministic EchoRipple test cycle."""
    echoripple = create_echoripple()

    payload = {
        "signal_type": "verified_echo",
        "source": "EchoStack",
        "timestamp": "auto",
        "ics_v2_ready": True
    }

    print("\n🌀 Starting EchoRipple Test Sequence...\n")
    result = await echoripple.receive_from_echostack(payload)

    print("✅ EchoRipple Output:")
    print(json.dumps(result, indent=2))
    print("\nICS-V2 Compliance:", result.get("ics_v2_compliant", False))


if __name__ == "__main__":
    asyncio.run(run_test())

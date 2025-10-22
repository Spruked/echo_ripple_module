#!/usr/bin/env bash
# ============================================================
#  EchoRipple Entrypoint Script
#  ------------------------------------------------------------
#  Boot sequence for EchoRipple + EthicsOverlay + RippleTrace
#  Author: Bryan A. Spruk
#  Project: Prometheus Prime Series AI
# ============================================================

set -e  # Exit on error
set -u  # Error on undefined vars

# -------------------------------
# 1. Environment Configuration
# -------------------------------
export PYTHONUNBUFFERED=1
export PROMETHEUS_CORE="ECHO_RIPPLE"
export SESSION_ID=$(uuidgen | cut -c1-8)

echo "==================================================="
echo "🌀 EchoRipple Booting — Session: $SESSION_ID"
echo "==================================================="

# -------------------------------
# 2. Dependency Verification
# -------------------------------
REQUIRED=("python3" "pip" "jq")
for cmd in "${REQUIRED[@]}"; do
    if ! command -v "$cmd" &>/dev/null; then
        echo "❌ Missing dependency: $cmd"
        exit 1
    fi
done
echo "✅ Dependencies verified."

# -------------------------------
# 3. Virtual Environment (optional)
# -------------------------------
if [ ! -d ".venv" ]; then
    echo "⚙️  Creating virtual environment..."
    python3 -m venv .venv
fi
source .venv/bin/activate
pip install --quiet --upgrade pip

# -------------------------------
# 4. Core Module Check
# -------------------------------
for mod in "ethics_overlay.py" "ripple_trace.py" "echo_ripple.py"; do
    if [ ! -f "$mod" ]; then
        echo "❌ Missing module: $mod"
        exit 1
    fi
done
echo "✅ All core modules present."

# -------------------------------
# 5. Launch Sequence
# -------------------------------
echo "🚀 Launching EchoRipple Core..."
python3 echo_ripple.py --session "$SESSION_ID" --trace ripple_trace_log.json

# -------------------------------
# 6. Post-Execution Summary
# -------------------------------
echo "---------------------------------------------------"
if [ -f "ripple_trace_log.json" ]; then
    echo "📜 Trace log available at ripple_trace_log.json"
    jq 'length' ripple_trace_log.json || echo "(jq summary unavailable)"
else
    echo "⚠️ No ripple trace log found."
fi

echo "🧭 Ethics Overlay active — see ethics_overlay_audit.json if generated."
echo "✅ EchoRipple session completed successfully."
echo "==================================================="

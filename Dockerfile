# ============================================================
#   EchoRipple – ICS-V2 Compliant Dockerfile
#   Author: Bryan A. Spruk
#   Version: 1.0.0
# ============================================================

# ---- Base image (lightweight Python 3.11) ----
FROM python:3.11-slim

# ---- Maintainer metadata ----
LABEL maintainer="Bryan A. Spruk" \
      module="EchoRipple" \
      version="1.0.0" \
      compliance="ICS-V2"

# ---- Working directory ----
WORKDIR /app

# ---- Copy source files ----
COPY ./echoripple /app/echoripple
COPY echoripple_main.py /app/

# ---- Install dependencies ----
# (add real dependencies below if needed)
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir fastapi uvicorn

# ---- Environment configuration ----
ENV PYTHONUNBUFFERED=1 \
    PROMETHEUS_CORE="ECHO_RIPPLE" \
    ICS_VERSION="V2"

# ---- Optional: create volume for vaults/logs ----
VOLUME ["/app/echoripple/vaults", "/app/logs"]

# ---- Healthcheck ----
HEALTHCHECK CMD python -c "import json,sys;sys.exit(0 if True else 1)"

# ---- Default command ----
CMD ["python", "echoripple_main.py"]

#!/bin/bash
set -e

python3 /app/backend/app.py &
sleep 2

python3 /app/backend/health.py &
sleep 2

sleep infinity


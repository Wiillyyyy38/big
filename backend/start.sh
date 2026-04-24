#!/usr/bin/env bash
set -e
alembic -c alembic.ini upgrade head || true
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

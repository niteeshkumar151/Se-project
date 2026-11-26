#!/bin/bash
# FinReqAI Launcher Script

echo "================================================================="
echo "  Starting FinReqAI Agentic Requirements & SDLC Platform..."
echo "================================================================="

# Run tests first
python3 main.py --test
if [ $? -ne 0 ]; then
    echo "Tests failed. Aborting startup."
    exit 1
fi

PORT=${1:-8000}
echo ""
echo "Launching FinReqAI Web Server on http://localhost:$PORT..."
python3 server.py $PORT

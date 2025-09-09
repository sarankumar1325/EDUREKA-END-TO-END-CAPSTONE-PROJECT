#!/bin/bash
# AdventureWorks ML Platform Setup with UV
echo "========================================"
echo "  AdventureWorks ML Platform Setup (UV)"
echo "========================================"
echo

# Check if UV is installed
if ! command -v uv &> /dev/null; then
    echo "❌ UV not found. Installing UV..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    source $HOME/.cargo/env
    echo "✅ UV installed successfully"
else
    echo "✅ UV is already installed"
fi

echo
echo "Step 1: Creating virtual environment with UV..."
uv venv

echo
echo "Step 2: Installing dependencies with UV..."
uv pip install -r requirements.txt

echo
echo "Step 3: Training ML models..."
uv run python build_models.py

echo
echo "Step 4: Starting Streamlit application..."
echo "Opening http://localhost:8501 in your browser..."
echo
echo "Press Ctrl+C to stop the application"
echo
uv run streamlit run app.py

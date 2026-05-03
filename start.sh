#!/bin/bash
# Quick start script for Vera Message Engine

set -e

echo "🚀 Vera Message Engine - Quick Start"
echo "======================================"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.8+"
    exit 1
fi

echo "✓ Python found: $(python3 --version)"
echo ""

# Create virtual environment if needed
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

echo "✓ Virtual environment ready"
echo ""

# Activate
echo "🔧 Installing dependencies..."
source venv/bin/activate
pip install -q -r requirements.txt

echo "✓ Dependencies installed"
echo ""

# Generate test data
if [ ! -f "test_contexts.json" ]; then
    echo "📊 Generating test contexts..."
    python3 generate_test_contexts.py
    echo "✓ Test contexts generated"
    echo ""
fi

# Start bot
echo "🌟 Starting Vera Message Engine..."
echo "   Bot running at http://localhost:5000"
echo "   Press Ctrl+C to stop"
echo ""

python app.py

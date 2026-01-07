#!/bin/bash

# Grant Document Classifier - Installation Script

echo "================================================"
echo "Grant Document Classifier - Installation"
echo "================================================"
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1)
if [ $? -eq 0 ]; then
    echo "✓ Python found: $python_version"
else
    echo "✗ Python 3 not found. Please install Python 3.8 or higher."
    exit 1
fi

echo ""
echo "Installing Python dependencies..."
echo ""

# Install dependencies
pip3 install -r requirements.txt --break-system-packages 2>/dev/null || pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo ""
    echo "✓ Installation successful!"
    echo ""
    echo "================================================"
    echo "To start the application, run:"
    echo "  streamlit run grant_classifier_app.py"
    echo ""
    echo "Or use the launcher script:"
    echo "  ./run.sh"
    echo "================================================"
else
    echo ""
    echo "✗ Installation failed. Please check error messages above."
    exit 1
fi

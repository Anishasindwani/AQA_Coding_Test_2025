#!/bin/bash
echo "🚀 Installing dependencies..."
pip install -r requirement.txt

echo "🧪 Running all test scenarios..."
pytest -v --html=report.html --self-contained-html

echo "✅ All tests completed. Report generated: report.html"

#!/usr/bin/env bash
# Runs once when the codespace is created.
# It installs the Python tools, the browser for Playwright and the Java tools, and waits for Juice Shop.
set -e

echo "Installing the Python tools (pytest, requests, Playwright) ..."
pip install --no-cache-dir -r requirements.txt

echo "Installing the browser for the UI tests (Chromium and its system libraries) ..."
playwright install --with-deps chromium

echo "Downloading the Java tools (JUnit, REST Assured, Playwright for Java) ..."
cd java
mvn -B -q dependency:go-offline test-compile > /dev/null
cd ..

echo "Waiting for Juice Shop on port 3000 ..."
for i in $(seq 1 60); do
  if curl -s http://localhost:3000/rest/admin/application-version > /dev/null; then
    echo "Juice Shop answers: $(curl -s http://localhost:3000/rest/admin/application-version)"
    break
  fi
  sleep 3
done
rm -rf .pytest_cache __pycache__ test-results screenshots

echo
echo "Lab 7 is ready. Open README.md and follow the steps."

#!/bin/bash
# ===============================
# Setup Script for Todo CLI
# ===============================
# This script:
# 1. Resets uncommitted changes (optional)
# 2. Upgrades build tools
# 3. Builds the Python package
# 4. Installs the package locally

set -e  # Stop if any command fails

# 1️⃣ Optional: discard local changes in git
# Uncomment the next line if you really want to reset changes
# git checkout -- .

# 2️⃣ Upgrade build tools
echo "Upgrading build tools..."
pip3 install --upgrade build setuptools wheel

# 3️⃣ Build the package
echo "Building the package..."
python3 -m build

# 4️⃣ Install the package locally
echo "Installing the package locally..."
pip3 install --upgrade .

# ✅ Done
echo "Todo CLI is ready! Run 'todo' to start."

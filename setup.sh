#!/bin/bash
# Setup script for OpenClaw India Financial Freedom Calculator Skill

set -e

echo "🇮🇳 Setting up India Financial Freedom Calculator Skill..."

# Get the script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# OpenClaw workspace path
OPENCLAW_WORKSPACE="${OPENCLAW_WORKSPACE:-$HOME/.openclaw/workspace}"
SKILL_DIR="$OPENCLAW_WORKSPACE/skills/india_financial_freedom"

echo "📁 Skill destination: $SKILL_DIR"

# Create skill directory
mkdir -p "$SKILL_DIR"

# Copy files
echo "📋 Copying skill files..."
cp "$SCRIPT_DIR/SKILL.md" "$SKILL_DIR/"
cp "$SCRIPT_DIR/fin_calculator.py" "$SKILL_DIR/"
cp "$SCRIPT_DIR/main.py" "$SKILL_DIR/"
cp "$SCRIPT_DIR/requirements.txt" "$SKILL_DIR/"
cp "$SCRIPT_DIR/README.md" "$SKILL_DIR/"

echo "✅ Skill files copied successfully!"
echo ""
echo "Next steps:"
echo "1. Run: openclaw doctor"
echo "   (Should list: india_financial_freedom ✅)"
echo ""
echo "2. Start OpenClaw:"
echo "   openclaw gateway --port 18789 --verbose"
echo ""
echo "3. In another terminal, test:"
echo "   openclaw agent --message \"I'm 30 years old and want to retire at 50 with ₹50k monthly expenses. What SIP do I need?\""
echo ""
echo "For more info: https://docs.openclaw.ai/tools/skills"

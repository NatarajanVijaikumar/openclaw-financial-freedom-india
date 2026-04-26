---
name: india_financial_freedom
description: Calculate retirement corpus, SIP requirements, tax optimization, and savings schemes for Indian FIRE planning
metadata: {"openclaw": {"emoji": "💰", "requires": {"bins": []}, "os": ["darwin", "linux", "win32"]}}
---

# 🇮🇳 India Financial Freedom Calculator

A comprehensive financial planning skill for Indian users planning Financial Independence, Retire Early (FIRE), and optimizing their investments.

## What This Skill Does

This skill helps users:
- **Calculate retirement corpus** needed based on current expenses and inflation
- **Determine monthly SIP** (Systematic Investment Plan) to reach retirement goals
- **Estimate income tax** using India FY 2025-26 tax slabs
- **Compare savings schemes**: PPF, EPF, NPS (National Pension System)
- **Plan emergency funds** and expense tracking
- **Optimize portfolio allocation** based on age and risk profile

## When to Use This Skill

Use this skill when users ask about:
- "How much do I need to save to retire at 45?"
- "What's my monthly SIP requirement?"
- "How much tax will I pay on my income?"
- "Should I invest in PPF or NPS?"
- "What's my emergency fund calculation?"
- "How should I allocate my portfolio?"
- Retirement planning, FIRE goals, tax optimization, investment strategies

## How to Use

When a user asks a financial question, provide them with:

1. **Retirement FIRE Plan**: Calculate target corpus, monthly SIP, and years to retirement
2. **Tax Calculation**: Estimate income tax based on their annual income (use India FY 2025-26 slabs)
3. **Savings Scheme Comparison**: Show returns from PPF (7.1% p.a., 15 yrs), EPF (8.15% p.a., employer/employee), NPS (varies by choice)
4. **Emergency Fund**: Recommend 6-12 months of expenses in liquid funds
5. **Portfolio Allocation**: Suggest debt-equity mix based on age (e.g., age 30 → 70% equity, 30% debt)

## Key Assumptions

- **Inflation**: 6% per annum
- **Pre-retirement returns**: 12% (equity/mutual funds)
- **Post-retirement withdrawal**: 8% (debt + equity mix)
- **Safe withdrawal rate**: 30x annual expenses (India-adapted)
- **Tax year**: FY 2025-26

## Example Interactions

**User**: "I'm 30 years old and earn ₹50 lakhs. How much tax do I owe?"
**Response**: "Based on FY 2025-26 slabs for standard deduction (₹75k), you'd pay approximately ₹X in tax (Y% effective rate)."

**User**: "I want to retire at 50 with ₹50k monthly expenses."
**Response**: "You need a corpus of ₹Y lakhs. With your current portfolio, invest ₹Z monthly via SIP. Consider PPF for tax-free growth (₹1.5L/yr 80C deduction)."

## Limitations

- Does not account for HRA, regional variations, or special tax regimes
- Investment returns are assumptions; actual returns may vary
- Recommendations are educational; users should consult a certified financial advisor

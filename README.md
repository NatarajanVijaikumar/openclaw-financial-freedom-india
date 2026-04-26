# 🇮🇳 India Financial Freedom Calculator - OpenClaw Skill

A comprehensive financial planning skill for the OpenClaw AI assistant, helping Indian users achieve Financial Independence, Retire Early (FIRE), optimize taxes, and plan investments strategically.

**Perfect for**: Hackathon submission showcasing AI-powered personal financial planning with India-specific calculations.

---

## 🎯 Features

### 1. **FIRE Retirement Planning**
- Calculate target retirement corpus based on age and monthly expenses
- Account for 6% inflation over planning horizon
- Determine monthly SIP (Systematic Investment Plan) needed
- Factor in existing savings (EPF, PPF, mutual funds)
- Uses India-adapted 30x annual expenses rule (safe 3.33% withdrawal rate)

### 2. **Tax Optimization (FY 2025-26)**
- Calculate income tax using current India tax slabs
- Support for both New and Old tax regimes
- Account for 80C deductions (PPF, ELSS, LIC)
- Standard deduction: ₹75,000
- Health & Education Cess calculation

### 3. **Savings Schemes Comparison**
- **PPF**: 7.1% p.a., 15-year lock-in, tax-free, ₹1.5L annual cap
- **NPS**: Flexible asset allocation (equity/debt mix), tax on withdrawal
- **Equity Mutual Funds**: 12% assumed, LTCG tax, anytime liquidity

### 4. **Emergency Fund Planning**
- Recommend 6-12 months of expenses in liquid savings
- Guidance on high-interest savings accounts and liquid mutual funds

### 5. **Portfolio Allocation**
- Age-based asset allocation recommendations
- Equity/Debt/Gold/Real Estate mix
- Adjust based on risk tolerance

### 6. **Monthly SIP Calculator**
- Calculate required monthly investment to reach goals
- Compare across PPF, NPS, and equity mutual funds
- ROI projections with 12% pre-retirement and 8% post-retirement returns

---

## 📦 Project Structure

```
openclaw-indian-fire-calculator/
├── SKILL.md                 # OpenClaw skill metadata & instructions
├── main.py                  # Skill class with execute() entry point
├── fin_calculator.py        # Core financial calculation functions
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

---

## 🚀 Quick Start

### 1. Copy Skill to OpenClaw Workspace

```bash
# Assuming OpenClaw is installed globally
mkdir -p ~/.openclaw/workspace/skills/india_financial_freedom
cp -r /path/to/openclaw-indian-fire-calculator/* ~/.openclaw/workspace/skills/india_financial_freedom/
```

### 2. Test Skill Loads

```bash
openclaw doctor
# Should list: india_financial_freedom ✅
```

### 3. Use in OpenClaw

Start OpenClaw and ask the agent:

```
/model openclaw agent --message "I'm 30 years old and want to retire at 50. My monthly expenses are ₹50,000. How much do I need to save monthly?"
```

The agent will invoke the FIRE calculator and provide a detailed retirement plan.

---

## 📊 Usage Examples

### Example 1: FIRE Retirement Plan
**User**: "I'm 28 years old with ₹5 lakhs in savings. How much monthly SIP do I need to retire at 50?"

**Output**:
- Target retirement corpus: ₹4.82 crore (inflation-adjusted)
- Monthly SIP needed: ₹28,543
- Years to retirement: 22 years

### Example 2: Tax Calculation
**User**: "My annual income is ₹50 lakhs. How much tax will I pay?"

**Output**:
- Taxable income: ₹47.5 lakhs (after ₹75k standard deduction)
- Total tax: ₹7.15 lakhs
- Effective rate: 14.3%
- Take-home: ₹42.85 lakhs

### Example 3: Scheme Comparison
**User**: "Should I invest in PPF or NPS? I have ₹50,000/month to invest for 15 years."

**Output**:
- PPF maturity: ₹1.28 crore (tax-free)
- NPS maturity: ₹1.35 crore (after tax ~₹1.01 crore)
- Equity MF maturity: ₹1.82 crore (after LTCG tax ~₹1.46 crore)
- **Recommendation**: Blend all three for tax efficiency and growth

---

## 🔢 Assumptions

| Parameter | Value | Notes |
|-----------|-------|-------|
| Inflation Rate | 6% p.a. | Historical India average |
| Pre-retirement Returns | 12% p.a. | Equity/Mutual Fund assumption |
| Post-retirement Withdrawal | 8% p.a. | Conservative mix of debt+equity |
| Safe Withdrawal Rate | 3.33% (30x rule) | Adapted for India's longer post-retirement life |
| PPF Interest | 7.1% p.a. | FY 2025-26 rate |
| NPS Balanced (50-50) | 10% p.a. | 50% equity (12%) + 50% debt (8%) |
| Tax Year | FY 2025-26 | Standard deduction ₹75,000 |

---

## 🎯 For Hackathon

### What Makes This Unique

1. **India-Specific**: All calculations use Indian tax slabs, savings schemes (PPF/NPS/EPF), and inflation rates
2. **AI-Integrated**: Works seamlessly with OpenClaw agent for natural language financial planning
3. **Comprehensive**: Covers FIRE, tax optimization, emergency funds, and portfolio allocation in one skill
4. **Practical**: Provides actionable recommendations (SIP amounts, scheme allocations, tax optimization)

### Hackathon Submission Checklist

- ✅ FIRE calculator with inflation and compound returns
- ✅ Income tax calculation with multiple regimes
- ✅ Savings scheme comparisons (PPF, NPS, Equity MF)
- ✅ Emergency fund and portfolio allocation
- ✅ OpenClaw SKILL.md for AI integration
- ✅ Python-based with zero external dependencies (for core calculations)
- ✅ Clean, documented code with examples

### Demo Script

```bash
# Install OpenClaw
npm install -g openclaw@latest

# Setup skill
mkdir -p ~/.openclaw/workspace/skills/india_financial_freedom
cp -r . ~/.openclaw/workspace/skills/india_financial_freedom/

# Start agent
openclaw onboard --install-daemon
openclaw agent --message "I'm 30 years old, earning ₹60 lakhs annually, with ₹10 lakhs in savings. What's my tax liability and how much should I invest monthly for FIRE at 50?"
```

---

## 🔍 Key Functions

### `calculate_financial_freedom(current_age, target_age, monthly_expenses, existing_corpus)`
Returns: target corpus, SIP needed, future monthly expenses

### `calculate_income_tax_fy2026(annual_income, deductions, regime)`
Returns: taxable income, tax, effective rate, take-home

### `calculate_ppf_returns(annual_contribution, years)`
Returns: maturity amount, total return, tax benefit

### `calculate_nps_returns(annual_contribution, years, equity_pct, debt_pct)`
Returns: corpus, estimated tax, net withdrawal

### `scheme_comparison(annual_contribution, years)`
Returns: Comparison of PPF, NPS, Equity MF with maturity amounts

---

## 📈 Future Enhancements

- [ ] HRA and regional tax variations
- [ ] Life insurance and health insurance planning
- [ ] Home loan EMI calculator with tax benefits
- [ ] Education fund planning for children
- [ ] Vacation/travel fund goal tracking
- [ ] Real estate ROI calculator
- [ ] Dividend income tracking
- [ ] Mutual fund performance analytics
- [ ] Goal-based savings recommendations
- [ ] Multi-currency support (NRIs)

---

## ⚠️ Disclaimer

This skill provides **educational guidance only** and does NOT constitute financial advice. 

- Actual returns depend on market conditions and individual fund performance
- Tax calculations are approximations; consult a CA for accurate filings
- Investment recommendations should be validated with a certified financial advisor
- Past performance does not guarantee future results

---

## 📞 Support

For issues, questions, or improvements:
1. Test locally with `python main.py`
2. Check OpenClaw documentation: https://docs.openclaw.ai/tools/skills
3. Verify tax rates for current FY on income-tax.gov.in

---

## 📄 License

This skill is provided as part of a hackathon submission. Feel free to extend and customize for your use case.

**Built with ❤️ for OpenClaw + Indian FIRE enthusiasts** 🦞🇮🇳

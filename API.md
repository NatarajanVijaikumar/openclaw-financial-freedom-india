# API Reference: India Financial Freedom Calculator

## Overview
Complete API documentation for the India Financial Freedom Calculator OpenClaw Skill.

---

## Core Functions

### 1. `calculate_financial_freedom(current_age, target_age, monthly_expenses, existing_corpus=0)`

**Purpose**: Calculate FIRE (Financial Independence, Retire Early) retirement plan.

**Parameters**:
- `current_age` (int): User's current age
- `target_age` (int): Desired retirement age
- `monthly_expenses` (float): Current monthly expenses in INR
- `existing_corpus` (float, optional): Existing savings (EPF, PPF, MF) in INR. Default: 0

**Returns**: Dictionary with keys:
- `future_monthly_expenses` (float): Inflation-adjusted monthly expenses at retirement
- `target_corpus` (float): Required retirement corpus (₹)
- `sip_needed` (float): Monthly SIP required (₹)
- `years_to_retire` (int): Years until retirement
- `existing_corpus_future_value` (float): Future value of existing savings (₹)

**Example**:
```python
result = calculate_financial_freedom(30, 50, 50000, 500000)
# {
#   'future_monthly_expenses': 160356.77,
#   'target_corpus': 57728438.50,
#   'sip_needed': 53479.91,
#   'years_to_retire': 20,
#   'existing_corpus_future_value': 4823146.55
# }
```

**Assumptions**:
- Inflation: 6% p.a.
- Pre-retirement return: 12% p.a. (equity/mutual funds)
- Safe withdrawal rate: 30x annual expenses (3.33%)

---

### 2. `calculate_income_tax_fy2026(annual_income, deductions=0, regime="new")`

**Purpose**: Calculate income tax for FY 2025-26 (AY 2026-27).

**Parameters**:
- `annual_income` (float): Gross annual income in INR
- `deductions` (float, optional): 80C deductions (PPF, ELSS, LIC, etc.) up to ₹1.5L. Default: 0
- `regime` (str, optional): "new" or "old". Default: "new"

**Returns**: Dictionary with keys:
- `taxable_income` (float): Taxable income after deductions (₹)
- `tax` (float): Income tax (₹)
- `cess` (float): Health & Education Cess 4% (₹)
- `total_tax` (float): Total tax (tax + cess) (₹)
- `effective_rate` (float): Effective tax rate (%)
- `take_home` (float): Take-home income (₹)
- `regime` (str): Regime used ("new" or "old")

**Example**:
```python
result = calculate_income_tax_fy2026(5000000, 150000, "new")
# {
#   'taxable_income': 4775000.0,
#   'tax': 1217500.0,
#   'cess': 48700.0,
#   'total_tax': 1266200.0,
#   'effective_rate': 25.32,
#   'take_home': 3733800.0,
#   'regime': 'new'
# }
```

**Tax Slabs (FY 2025-26, New Regime)**:
- ₹0 - ₹3,00,000: 0%
- ₹3,00,001 - ₹4,00,000: 5%
- ₹4,00,001 - ₹6,00,000: 10%
- ₹6,00,001 - ₹8,00,000: 15%
- ₹8,00,001 - ₹10,00,000: 20%
- ₹10,00,001 - ₹12,00,000: 25%
- ₹12,00,001+: 30%
- Plus: 4% H&E Cess on tax

---

### 3. `calculate_ppf_returns(annual_contribution, years=15, rate=0.071)`

**Purpose**: Calculate PPF (Public Provident Fund) maturity and returns.

**Parameters**:
- `annual_contribution` (float): Annual PPF contribution in INR (max ₹1.5L)
- `years` (int, optional): Investment period. Default: 15
- `rate` (float, optional): Interest rate p.a. Default: 0.071 (7.1%)

**Returns**: Dictionary with keys:
- `annual_contribution` (float)
- `years` (int)
- `total_contribution` (float): Sum of all contributions (₹)
- `total_return` (float): Total interest earned (₹)
- `maturity_amount` (float): Final maturity amount (₹)
- `effective_rate` (float): Effective return rate (%)
- `tax_benefit` (str): Tax benefit description

**Example**:
```python
result = calculate_ppf_returns(150000, 15)
# {
#   'annual_contribution': 150000.0,
#   'years': 15,
#   'total_contribution': 2250000.0,
#   'total_return': 1818209.22,
#   'maturity_amount': 4068209.22,
#   'effective_rate': 80.81,
#   'tax_benefit': 'Tax-free (80C deduction + interest exempt)'
# }
```

**Features**:
- Tax-free interest income
- 80C deduction (₹1.5L annual cap)
- 15-year lock-in period
- Partial withdrawal after 7 years

---

### 4. `calculate_nps_returns(annual_contribution, years, equity_pct=50, debt_pct=50)`

**Purpose**: Calculate NPS (National Pension System) returns with flexible asset allocation.

**Parameters**:
- `annual_contribution` (float): Annual NPS contribution in INR
- `years` (int): Investment period
- `equity_pct` (float, optional): Percentage in equity. Default: 50
- `debt_pct` (float, optional): Percentage in debt. Default: 50

**Returns**: Dictionary with keys:
- `annual_contribution` (float)
- `years` (int)
- `asset_allocation` (str): Description of allocation
- `blended_return_rate` (float): Blended return rate (%)
- `total_contribution` (float): Sum of contributions (₹)
- `total_return` (float): Total returns (₹)
- `maturity_corpus` (float): Final corpus (₹)
- `estimated_tax` (float): Estimated tax on withdrawal (₹)
- `net_withdrawal` (float): Net amount after tax (₹)
- `tax_benefit` (str): Tax benefit description

**Example**:
```python
result = calculate_nps_returns(150000, 15, 50, 50)
# {
#   'annual_contribution': 150000.0,
#   'years': 15,
#   'asset_allocation': '50% Equity, 50% Debt',
#   'blended_return_rate': 10.0,
#   'total_contribution': 2250000.0,
#   'total_return': 2992459.48,
#   'maturity_corpus': 5242459.48,
#   'estimated_tax': 786368.92,
#   'net_withdrawal': 4456090.56,
#   'tax_benefit': 'Partial tax deduction, taxed on withdrawal'
# }
```

**Assumed Returns**:
- Equity: 12% p.a.
- Debt: 8% p.a.

---

### 5. `calculate_emergency_fund(monthly_expenses, months=6)`

**Purpose**: Calculate emergency fund requirement.

**Parameters**:
- `monthly_expenses` (float): Monthly expenses in INR
- `months` (int, optional): Months to cover (6-12 recommended). Default: 6

**Returns**: Dictionary with keys:
- `monthly_expenses` (float)
- `months_covered` (int)
- `emergency_fund` (float): Amount to keep in liquid savings (₹)
- `recommendation` (str): Storage recommendation

**Example**:
```python
result = calculate_emergency_fund(50000, 6)
# {
#   'monthly_expenses': 50000.0,
#   'months_covered': 6,
#   'emergency_fund': 300000.0,
#   'recommendation': 'Keep ₹300000 in liquid savings (savings account/liquid mutual funds)'
# }
```

---

### 6. `calculate_portfolio_allocation(age)`

**Purpose**: Recommend asset allocation based on age.

**Parameters**:
- `age` (int): Current age

**Returns**: Dictionary with keys:
- `age` (int)
- `equity_percentage` (int): Recommended equity allocation (%)
- `debt_percentage` (int): Recommended debt allocation (%)
- `gold_percentage` (int): Recommended gold allocation (%)
- `real_estate_percentage` (int): Recommended real estate allocation (%)
- `note` (str): Additional guidance

**Example**:
```python
result = calculate_portfolio_allocation(30)
# {
#   'age': 30,
#   'equity_percentage': 55,
#   'debt_percentage': 30,
#   'gold_percentage': 5,
#   'real_estate_percentage': 10,
#   'note': 'This is a basic recommendation. Adjust based on risk tolerance and goals.'
# }
```

**Allocation Rule**: 
- Equity = max(20, min(80, 100 - age)) - 15
- Debt = 100 - equity - 15
- Gold = 5%
- Real Estate = 10%

---

### 7. `scheme_comparison(annual_contribution, years)`

**Purpose**: Compare returns across PPF, NPS (50-50), and Equity Mutual Funds.

**Parameters**:
- `annual_contribution` (float): Annual investment amount in INR
- `years` (int): Investment period

**Returns**: Dictionary with keys:
- `annual_contribution` (float)
- `investment_years` (int)
- `schemes` (dict): Contains three schemes:
  - `ppf`: {maturity, tax_status, liquidity, risk}
  - `nps_balanced`: {maturity, tax_status, liquidity, risk}
  - `equity_mutual_funds`: {maturity, tax_status, liquidity, risk}
- `recommendation` (str): Best combination strategy

**Example**:
```python
result = scheme_comparison(150000, 15)
# Returns comparison of all three schemes with maturity amounts
```

---

## OpenClaw Skill Integration

### Input Parameters (for `IndiaFinancialFreedomSkill.execute()`)

**Action: "fire"**
```json
{
  "action": "fire",
  "current_age": 30,
  "target_age": 50,
  "monthly_expenses": 50000,
  "existing_corpus": 500000
}
```

**Action: "tax"**
```json
{
  "action": "tax",
  "annual_income": 5000000,
  "deductions": 150000,
  "regime": "new"
}
```

**Action: "ppf"**
```json
{
  "action": "ppf",
  "annual_contribution": 150000,
  "years": 15
}
```

**Action: "nps"**
```json
{
  "action": "nps",
  "annual_contribution": 150000,
  "years": 15,
  "equity_percentage": 50,
  "debt_percentage": 50
}
```

**Action: "emergency"**
```json
{
  "action": "emergency",
  "monthly_expenses": 50000,
  "months": 6
}
```

**Action: "portfolio"**
```json
{
  "action": "portfolio",
  "age": 30
}
```

**Action: "compare"**
```json
{
  "action": "compare",
  "annual_contribution": 150000,
  "years": 15
}
```

---

## Testing

Run the test suite:
```bash
python3 test_calculator.py
```

This runs 7 comprehensive tests covering all calculators and displays formatted results.

---

## Notes

- All amounts are in Indian Rupees (₹)
- Calculations are approximations; actual results vary based on market conditions
- Tax calculations are for FY 2025-26; update slabs annually
- Consult a Certified Financial Advisor for personalized advice
- Investment returns are assumptions; not guarantees

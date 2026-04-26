"""
India-based financial calculations for FIRE planning, tax optimization, and savings schemes.
All amounts in INR. Assumptions as of FY 2025-26.
"""

def calculate_financial_freedom(current_age, target_age, monthly_expenses, existing_corpus=0):
    """
    Calculates the required retirement corpus and SIP needed.
    
    Assumptions (India context):
    - Inflation Rate: 6%
    - Post-retirement return (Safe withdrawal): 8% (Debt + Equity mix)
    - Pre-retirement return: 12% (Equity Mutual Funds)
    
    Args:
        current_age (int): Current age of user
        target_age (int): Target retirement age
        monthly_expenses (float): Current monthly expenses in INR
        existing_corpus (float): Existing savings (EPF, PPF, MF) in INR
    
    Returns:
        dict: Keys: future_monthly_expenses, target_corpus, sip_needed, years_to_retire
    """
    years_to_retire = target_age - current_age
    if years_to_retire <= 0:
        return {"error": "Target age must be greater than current age"}
    
    inflation_rate = 0.06
    pre_retire_return = 0.12
    
    # 1. Calculate future monthly expenses adjusted for inflation
    future_monthly_expenses = monthly_expenses * ((1 + inflation_rate) ** years_to_retire)
    
    # 2. Calculate Target Corpus (Using the 30x rule, safer for India)
    # Annual expenses * 30 provides a 3.33% withdrawal rate
    target_corpus = (future_monthly_expenses * 12) * 30
    
    # 3. Calculate future value of existing corpus (e.g., EPF, PPF, existing MFs)
    fv_existing_corpus = existing_corpus * ((1 + pre_retire_return) ** years_to_retire)
    
    # 4. Shortfall to be met via SIP
    shortfall = max(0, target_corpus - fv_existing_corpus)
    
    # 5. Calculate monthly SIP needed to reach shortfall
    monthly_rate = pre_retire_return / 12
    total_months = years_to_retire * 12
    
    if shortfall > 0:
        sip_needed = (shortfall * monthly_rate) / (((1 + monthly_rate) ** total_months) - 1)
    else:
        sip_needed = 0

    return {
        "future_monthly_expenses": round(future_monthly_expenses, 2),
        "target_corpus": round(target_corpus, 2),
        "sip_needed": round(sip_needed, 2),
        "years_to_retire": years_to_retire,
        "existing_corpus_future_value": round(fv_existing_corpus, 2)
    }


def calculate_income_tax_fy2026(annual_income, deductions=0, regime="new"):
    """
    Calculate income tax for FY 2025-26 (AY 2026-27) in India.
    
    Args:
        annual_income (float): Gross annual income in INR
        deductions (float): Total 80C deductions (PPF, ELSS, etc.) up to ₹1.5L
        regime (str): "new" (default) or "old"
    
    Returns:
        dict: Keys: taxable_income, tax, effective_rate, cess, total_tax
    """
    standard_deduction = 75000  # FY 2025-26
    deductions = min(deductions, 150000)  # 80C cap
    
    taxable_income = max(0, annual_income - standard_deduction - deductions)
    
    if regime == "new":
        # New tax regime (simplified slabs, FY 2025-26)
        tax = 0
        if taxable_income > 1200000:
            tax += (taxable_income - 1200000) * 0.30
            taxable_income = 1200000
        if taxable_income > 1000000:
            tax += (taxable_income - 1000000) * 0.25
            taxable_income = 1000000
        if taxable_income > 800000:
            tax += (taxable_income - 800000) * 0.20
            taxable_income = 800000
        if taxable_income > 600000:
            tax += (taxable_income - 600000) * 0.15
            taxable_income = 600000
        if taxable_income > 400000:
            tax += (taxable_income - 400000) * 0.10
            taxable_income = 400000
        if taxable_income > 300000:
            tax += (taxable_income - 300000) * 0.05
            taxable_income = 300000
    else:
        # Old tax regime (more slabs, allows deductions)
        tax = 0
        if taxable_income > 1000000:
            tax += (taxable_income - 1000000) * 0.30
            taxable_income = 1000000
        if taxable_income > 500000:
            tax += (taxable_income - 500000) * 0.20
            taxable_income = 500000
        if taxable_income > 250000:
            tax += (taxable_income - 250000) * 0.05
    
    # Health & Education Cess: 4% on tax
    cess = tax * 0.04
    total_tax = tax + cess
    
    effective_rate = (total_tax / annual_income * 100) if annual_income > 0 else 0
    
    return {
        "taxable_income": round(taxable_income, 2),
        "tax": round(tax, 2),
        "cess": round(cess, 2),
        "total_tax": round(total_tax, 2),
        "effective_rate": round(effective_rate, 2),
        "take_home": round(annual_income - total_tax, 2),
        "regime": regime
    }


def calculate_ppf_returns(annual_contribution, years=15, rate=0.071):
    """
    Calculate PPF (Public Provident Fund) returns over 15 years (or custom period).
    PPF is locked-in for 15 years, tax-free.
    
    Args:
        annual_contribution (float): Annual PPF contribution (max ₹1.5L, counts toward 80C)
        years (int): Investment period (default 15 years)
        rate (float): Interest rate (default 7.1% p.a.)
    
    Returns:
        dict: Keys: total_contribution, total_return, maturity_amount, effective_rate
    """
    # PPF compounds annually
    maturity_amount = 0
    total_contribution = 0
    
    for year in range(1, years + 1):
        total_contribution += annual_contribution
        maturity_amount = total_contribution * ((1 + rate) ** (years - year + 1))
    
    # Recalculate more accurately using FV formula
    if rate > 0:
        maturity_amount = annual_contribution * (((1 + rate) ** (years + 1) - (1 + rate)) / rate)
    else:
        maturity_amount = annual_contribution * years
    
    total_contribution = annual_contribution * years
    total_return = maturity_amount - total_contribution
    
    return {
        "annual_contribution": round(annual_contribution, 2),
        "years": years,
        "total_contribution": round(total_contribution, 2),
        "total_return": round(total_return, 2),
        "maturity_amount": round(maturity_amount, 2),
        "effective_rate": round((total_return / total_contribution * 100), 2) if total_contribution > 0 else 0,
        "tax_benefit": "Tax-free (80C deduction + interest exempt)"
    }


def calculate_nps_returns(annual_contribution, years, equity_pct=50, debt_pct=50):
    """
    Calculate NPS (National Pension System) returns with flexible asset allocation.
    
    Args:
        annual_contribution (float): Annual NPS contribution
        years (int): Investment period
        equity_pct (float): Percentage in equity (default 50%)
        debt_pct (float): Percentage in debt (default 50%)
    
    Returns:
        dict: Keys: corpus, contribution, returns, withdrawal_tax, net_withdrawal
    """
    # Assumed returns
    equity_return = 0.12
    debt_return = 0.08
    
    blended_return = (equity_return * equity_pct / 100) + (debt_return * debt_pct / 100)
    
    # Future value of annuity
    total_contribution = annual_contribution * years
    corpus = 0
    for year in range(years):
        corpus += annual_contribution * ((1 + blended_return) ** (years - year))
    
    total_return = corpus - total_contribution
    
    # Tax on withdrawal (60% if lump sum taken at retirement)
    taxable_corpus = corpus * 0.60
    withdrawal_tax_contribution = taxable_corpus * 0.25  # Approx 25% tax rate
    net_withdrawal = corpus - withdrawal_tax_contribution
    
    return {
        "annual_contribution": round(annual_contribution, 2),
        "years": years,
        "asset_allocation": f"{equity_pct}% Equity, {debt_pct}% Debt",
        "blended_return_rate": round(blended_return * 100, 2),
        "total_contribution": round(total_contribution, 2),
        "total_return": round(total_return, 2),
        "maturity_corpus": round(corpus, 2),
        "estimated_tax": round(withdrawal_tax_contribution, 2),
        "net_withdrawal": round(net_withdrawal, 2),
        "tax_benefit": "Partial tax deduction, taxed on withdrawal"
    }


def calculate_emergency_fund(monthly_expenses, months=6):
    """
    Calculate emergency fund recommendation.
    
    Args:
        monthly_expenses (float): Monthly expenses
        months (int): Months to cover (default 6, recommended 6-12)
    
    Returns:
        dict: Emergency fund amount and recommendation
    """
    emergency_fund = monthly_expenses * months
    
    return {
        "monthly_expenses": round(monthly_expenses, 2),
        "months_covered": months,
        "emergency_fund": round(emergency_fund, 2),
        "recommendation": f"Keep ₹{round(emergency_fund, 2)} in liquid savings (savings account/liquid mutual funds)"
    }


def calculate_portfolio_allocation(age):
    """
    Recommend asset allocation based on age (simple rule: 100 - age for equity %).
    
    Args:
        age (int): Current age
    
    Returns:
        dict: Suggested allocation percentages
    """
    equity_pct = max(20, min(80, 100 - age))  # Between 20% and 80%
    debt_pct = 100 - equity_pct
    gold_pct = 5
    real_estate_pct = 10
    
    # Redistribute to fit 100%
    equity_pct -= 15
    debt_pct = 100 - equity_pct - gold_pct - real_estate_pct
    
    return {
        "age": age,
        "equity_percentage": equity_pct,
        "debt_percentage": debt_pct,
        "gold_percentage": gold_pct,
        "real_estate_percentage": real_estate_pct,
        "note": "This is a basic recommendation. Adjust based on risk tolerance and goals."
    }


def scheme_comparison(annual_contribution, years):
    """
    Compare returns across PPF, NPS (50-50), and Equity Mutual Funds.
    
    Args:
        annual_contribution (float): Annual investment amount
        years (int): Investment period
    
    Returns:
        dict: Comparison of all three schemes
    """
    ppf = calculate_ppf_returns(annual_contribution, years)
    nps = calculate_nps_returns(annual_contribution, years, 50, 50)
    
    # Equity MF (assumed 12% return)
    equity_return = 0.12
    total_contribution = annual_contribution * years
    corpus_equity = 0
    for year in range(years):
        corpus_equity += annual_contribution * ((1 + equity_return) ** (years - year))
    
    return {
        "annual_contribution": round(annual_contribution, 2),
        "investment_years": years,
        "schemes": {
            "ppf": {
                "maturity": ppf["maturity_amount"],
                "tax_status": "Tax-free",
                "liquidity": "Locked 15 years",
                "risk": "Very Low"
            },
            "nps_balanced": {
                "maturity": nps["maturity_corpus"],
                "tax_status": "Partially taxed",
                "liquidity": "After 60 (flexible withdrawal)",
                "risk": "Medium"
            },
            "equity_mutual_funds": {
                "maturity": round(corpus_equity, 2),
                "tax_status": "LTCG tax after 1 year",
                "liquidity": "Anytime",
                "risk": "High"
            }
        },
        "recommendation": "Combine PPF (tax-free, safe) + NPS (flexible) + Equity MF (growth) for diversified FIRE portfolio"
    }

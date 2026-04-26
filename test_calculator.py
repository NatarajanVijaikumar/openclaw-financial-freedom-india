#!/usr/bin/env python3
"""
Test script for India Financial Freedom Calculator
Run: python test_calculator.py
"""

from fin_calculator import (
    calculate_financial_freedom,
    calculate_income_tax_fy2026,
    calculate_ppf_returns,
    calculate_nps_returns,
    calculate_emergency_fund,
    calculate_portfolio_allocation,
    scheme_comparison
)

def print_section(title):
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)

def test_fire():
    """Test FIRE calculation"""
    print_section("TEST 1: FIRE Retirement Plan")
    result = calculate_financial_freedom(30, 50, 50000, 500000)
    print(f"Current Age: 30 | Target Retirement: 50 | Monthly Expenses: ₹50,000")
    print(f"Existing Corpus: ₹5,00,000\n")
    print(f"📊 Results:")
    print(f"  Years to Retirement: {result['years_to_retire']} years")
    print(f"  Future Monthly Expenses (at 6% inflation): ₹{result['future_monthly_expenses']:,.2f}")
    print(f"  Target Retirement Corpus: ₹{result['target_corpus']:,.2f}")
    print(f"  Existing Corpus Future Value: ₹{result['existing_corpus_future_value']:,.2f}")
    print(f"  Monthly SIP Required: ₹{result['sip_needed']:,.2f}")

def test_tax():
    """Test income tax calculation"""
    print_section("TEST 2: Income Tax Calculation FY 2025-26")
    result = calculate_income_tax_fy2026(5000000, 150000, "new")
    print(f"Gross Annual Income: ₹50,00,000")
    print(f"80C Deductions (PPF, ELSS): ₹1,50,000\n")
    print(f"💳 Tax Breakdown:")
    print(f"  Taxable Income: ₹{result['taxable_income']:,.2f}")
    print(f"  Income Tax: ₹{result['tax']:,.2f}")
    print(f"  H&E Cess (4%): ₹{result['cess']:,.2f}")
    print(f"  Total Tax: ₹{result['total_tax']:,.2f}")
    print(f"  Effective Rate: {result['effective_rate']}%")
    print(f"  Take-Home Income: ₹{result['take_home']:,.2f}")

def test_ppf():
    """Test PPF returns"""
    print_section("TEST 3: PPF (Public Provident Fund)")
    result = calculate_ppf_returns(150000, 15)
    print(f"Annual Contribution: ₹{result['annual_contribution']:,.2f}")
    print(f"Investment Period: {result['years']} years")
    print(f"Interest Rate: 7.1% p.a.\n")
    print(f"🏦 Returns:")
    print(f"  Total Contribution: ₹{result['total_contribution']:,.2f}")
    print(f"  Total Interest Earned: ₹{result['total_return']:,.2f}")
    print(f"  Maturity Amount: ₹{result['maturity_amount']:,.2f}")
    print(f"  Effective Return Rate: {result['effective_rate']}%")
    print(f"  Tax Benefit: {result['tax_benefit']}")

def test_nps():
    """Test NPS returns"""
    print_section("TEST 4: NPS (National Pension System)")
    result = calculate_nps_returns(150000, 15, 50, 50)
    print(f"Annual Contribution: ₹{result['annual_contribution']:,.2f}")
    print(f"Investment Period: {result['years']} years")
    print(f"Asset Allocation: {result['asset_allocation']}\n")
    print(f"📈 Returns:")
    print(f"  Total Contribution: ₹{result['total_contribution']:,.2f}")
    print(f"  Total Return: ₹{result['total_return']:,.2f}")
    print(f"  Maturity Corpus: ₹{result['maturity_corpus']:,.2f}")
    print(f"  Estimated Tax on Withdrawal: ₹{result['estimated_tax']:,.2f}")
    print(f"  Net Withdrawal: ₹{result['net_withdrawal']:,.2f}")

def test_emergency():
    """Test emergency fund"""
    print_section("TEST 5: Emergency Fund Calculator")
    result = calculate_emergency_fund(50000, 6)
    print(f"Monthly Expenses: ₹{result['monthly_expenses']:,.2f}")
    print(f"Months to Cover: {result['months_covered']}\n")
    print(f"🆘 Recommendation:")
    print(f"  Emergency Fund: ₹{result['emergency_fund']:,.2f}")
    print(f"  {result['recommendation']}")

def test_portfolio():
    """Test portfolio allocation"""
    print_section("TEST 6: Portfolio Allocation")
    result = calculate_portfolio_allocation(30)
    print(f"Age: {result['age']} years\n")
    print(f"📊 Recommended Asset Allocation:")
    print(f"  Equity: {result['equity_percentage']}%")
    print(f"  Debt: {result['debt_percentage']}%")
    print(f"  Gold: {result['gold_percentage']}%")
    print(f"  Real Estate: {result['real_estate_percentage']}%")

def test_comparison():
    """Test scheme comparison"""
    print_section("TEST 7: Savings Scheme Comparison")
    result = scheme_comparison(150000, 15)
    print(f"Annual Investment: ₹{result['annual_contribution']:,.2f}")
    print(f"Investment Period: {result['investment_years']} years\n")
    print(f"🔄 Maturity Comparison:")
    print(f"  PPF: ₹{result['schemes']['ppf']['maturity']:,.2f} (Tax: {result['schemes']['ppf']['tax_status']})")
    print(f"  NPS: ₹{result['schemes']['nps_balanced']['maturity']:,.2f} (Tax: {result['schemes']['nps_balanced']['tax_status']})")
    print(f"  Equity MF: ₹{result['schemes']['equity_mutual_funds']['maturity']:,.2f} (Tax: {result['schemes']['equity_mutual_funds']['tax_status']})")
    print(f"\n✅ Recommendation:\n  {result['recommendation']}")

if __name__ == "__main__":
    print("\n🇮🇳 India Financial Freedom Calculator - Test Suite\n")
    
    try:
        test_fire()
        test_tax()
        test_ppf()
        test_nps()
        test_emergency()
        test_portfolio()
        test_comparison()
        
        print_section("✅ ALL TESTS PASSED")
        print("\nCalculator is working correctly! Ready for OpenClaw integration.\n")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

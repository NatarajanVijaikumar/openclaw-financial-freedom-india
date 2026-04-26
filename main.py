"""
OpenClaw Skill: India Financial Freedom Calculator
Exposes Indian financial planning functions as callable tools for the OpenClaw agent.
"""

from openclaw.skill import Skill, SkillInput
from fin_calculator import (
    calculate_financial_freedom,
    calculate_income_tax_fy2026,
    calculate_ppf_returns,
    calculate_nps_returns,
    calculate_emergency_fund,
    calculate_portfolio_allocation,
    scheme_comparison
)


class IndiaFinancialFreedomSkill(Skill):
    name = "IndiaFinancialFreedomCalculator"
    description = "Comprehensive financial planning for Indian FIRE goals, tax optimization, and savings schemes"

    def execute(self, inputs: SkillInput) -> str:
        """
        Main entry point. Routes to appropriate calculator based on action.
        """
        action = inputs.get("action", "fire")
        
        try:
            if action == "fire":
                return self._calculate_fire(inputs)
            elif action == "tax":
                return self._calculate_tax(inputs)
            elif action == "ppf":
                return self._calculate_ppf(inputs)
            elif action == "nps":
                return self._calculate_nps(inputs)
            elif action == "emergency":
                return self._calculate_emergency(inputs)
            elif action == "portfolio":
                return self._calculate_portfolio(inputs)
            elif action == "compare":
                return self._compare_schemes(inputs)
            else:
                return "❓ Unknown action. Supported: fire, tax, ppf, nps, emergency, portfolio, compare"
        except Exception as e:
            return f"❌ Error: {str(e)}"

    def _calculate_fire(self, inputs: SkillInput) -> str:
        """Calculate FIRE plan with retirement corpus and SIP."""
        current_age = inputs.get("current_age")
        target_age = inputs.get("target_age")
        monthly_expenses = inputs.get("monthly_expenses")
        existing_corpus = inputs.get("existing_corpus", 0)
        
        if not all([current_age, target_age, monthly_expenses]):
            return "❌ Missing required inputs: current_age, target_age, monthly_expenses"
        
        result = calculate_financial_freedom(current_age, target_age, monthly_expenses, existing_corpus)
        
        if "error" in result:
            return f"❌ {result['error']}"
        
        response = (
            f"📊 **Your Indian FIRE Plan**\n\n"
            f"**Current Status:**\n"
            f"• Age: {current_age} years\n"
            f"• Target Retirement Age: {target_age} years\n"
            f"• Years to Retirement: {result['years_to_retire']} years\n"
            f"• Current Monthly Expenses: ₹{monthly_expenses:,.2f}\n\n"
            f"**Projections (at 6% inflation):**\n"
            f"• Future Monthly Expenses: ₹{result['future_monthly_expenses']:,.2f}\n"
            f"• **Target Retirement Corpus: ₹{result['target_corpus']:,.2f}** (30x annual expenses)\n"
            f"• Existing Corpus Future Value: ₹{result['existing_corpus_future_value']:,.2f}\n\n"
            f"**Action Required:**\n"
            f"• **Monthly SIP Needed: ₹{result['sip_needed']:,.2f}** (assuming 12% returns)\n\n"
            f"💡 **Tips:**\n"
            f"• Maximize PPF (₹1.5L/year for 80C deduction, 7.1% tax-free returns)\n"
            f"• Use employer EPF for steady 8.15% returns\n"
            f"• Invest remaining SIP in diversified equity mutual funds\n"
            f"• Review and rebalance annually"
        )
        return response

    def _calculate_tax(self, inputs: SkillInput) -> str:
        """Calculate income tax for FY 2025-26."""
        annual_income = inputs.get("annual_income")
        deductions = inputs.get("deductions", 0)
        regime = inputs.get("regime", "new")
        
        if not annual_income:
            return "❌ Missing required input: annual_income"
        
        result = calculate_income_tax_fy2026(annual_income, deductions, regime)
        
        response = (
            f"💳 **Income Tax Calculation (FY 2025-26)**\n\n"
            f"**Your Income:**\n"
            f"• Gross Annual Income: ₹{annual_income:,.2f}\n"
            f"• 80C Deductions (PPF, ELSS, etc.): ₹{deductions:,.2f}\n"
            f"• Standard Deduction: ₹75,000\n"
            f"• **Taxable Income: ₹{result['taxable_income']:,.2f}**\n\n"
            f"**Tax Breakdown:**\n"
            f"• Income Tax: ₹{result['tax']:,.2f}\n"
            f"• Health & Education Cess (4%): ₹{result['cess']:,.2f}\n"
            f"• **Total Tax: ₹{result['total_tax']:,.2f}**\n"
            f"• **Effective Tax Rate: {result['effective_rate']}%**\n\n"
            f"**Your Take-Home: ₹{result['take_home']:,.2f}**\n\n"
            f"💡 **Tax Optimization Tips:**\n"
            f"• Invest ₹1.5L in PPF/ELSS/LIC for Section 80C deduction\n"
            f"• Consider Health Insurance (80D) for additional deductions\n"
            f"• Home Loan Interest (80EE) if applicable\n"
            f"• Regime Used: {result['regime'].upper()}"
        )
        return response

    def _calculate_ppf(self, inputs: SkillInput) -> str:
        """Calculate PPF returns."""
        annual_contribution = inputs.get("annual_contribution")
        years = inputs.get("years", 15)
        
        if not annual_contribution:
            return "❌ Missing required input: annual_contribution"
        
        result = calculate_ppf_returns(annual_contribution, years)
        
        response = (
            f"🏦 **PPF (Public Provident Fund) Calculation**\n\n"
            f"**Investment Details:**\n"
            f"• Annual Contribution: ₹{result['annual_contribution']:,.2f}\n"
            f"• Investment Period: {result['years']} years\n"
            f"• Interest Rate: 7.1% p.a. (compounded annually)\n"
            f"• Maximum Annual Contribution: ₹1,50,000\n\n"
            f"**Returns:**\n"
            f"• Total Contribution: ₹{result['total_contribution']:,.2f}\n"
            f"• Total Interest Earned: ₹{result['total_return']:,.2f}\n"
            f"• **Maturity Amount: ₹{result['maturity_amount']:,.2f}**\n"
            f"• Effective Return Rate: {result['effective_rate']}%\n\n"
            f"**Tax & Liquidity:**\n"
            f"• {result['tax_benefit']}\n"
            f"• Lock-in Period: 15 years\n"
            f"• Partial withdrawal allowed after 7 years\n"
            f"• Counts toward Section 80C (₹1.5L annual cap)"
        )
        return response

    def _calculate_nps(self, inputs: SkillInput) -> str:
        """Calculate NPS returns."""
        annual_contribution = inputs.get("annual_contribution")
        years = inputs.get("years")
        equity_pct = inputs.get("equity_percentage", 50)
        debt_pct = inputs.get("debt_percentage", 50)
        
        if not annual_contribution or not years:
            return "❌ Missing required inputs: annual_contribution, years"
        
        result = calculate_nps_returns(annual_contribution, years, equity_pct, debt_pct)
        
        response = (
            f"📈 **NPS (National Pension System) Calculation**\n\n"
            f"**Investment Details:**\n"
            f"• Annual Contribution: ₹{result['annual_contribution']:,.2f}\n"
            f"• Investment Period: {result['years']} years\n"
            f"• Asset Allocation: {result['asset_allocation']}\n"
            f"• Blended Return Rate: {result['blended_return_rate']}% p.a.\n\n"
            f"**Returns:**\n"
            f"• Total Contribution: ₹{result['total_contribution']:,.2f}\n"
            f"• Total Return: ₹{result['total_return']:,.2f}\n"
            f"• **Maturity Corpus: ₹{result['maturity_corpus']:,.2f}**\n\n"
            f"**Tax Considerations:**\n"
            f"• {result['tax_benefit']}\n"
            f"• Estimated Tax on Withdrawal: ₹{result['estimated_tax']:,.2f}\n"
            f"• **Net Withdrawal: ₹{result['net_withdrawal']:,.2f}**\n"
            f"• Withdrawals allowed from age 60 (flexible tier from 50)\n"
            f"• Section 80C deduction (Employee: ₹2.5L annual cap)"
        )
        return response

    def _calculate_emergency(self, inputs: SkillInput) -> str:
        """Calculate emergency fund."""
        monthly_expenses = inputs.get("monthly_expenses")
        months = inputs.get("months", 6)
        
        if not monthly_expenses:
            return "❌ Missing required input: monthly_expenses"
        
        result = calculate_emergency_fund(monthly_expenses, months)
        
        response = (
            f"🆘 **Emergency Fund Calculator**\n\n"
            f"**Your Numbers:**\n"
            f"• Monthly Expenses: ₹{result['monthly_expenses']:,.2f}\n"
            f"• Months to Cover: {result['months_covered']}\n\n"
            f"**Recommendation:**\n"
            f"• **Emergency Fund: ₹{result['emergency_fund']:,.2f}**\n"
            f"• {result['recommendation']}\n\n"
            f"💡 **Tips:**\n"
            f"• Keep 6 months for stability; 12 months if self-employed\n"
            f"• Use high-interest savings account (3-4% p.a.)\n"
            f"• Liquid mutual funds offer 4-5% returns + tax efficiency\n"
            f"• Do NOT invest emergency fund in equity/long-term assets"
        )
        return response

    def _calculate_portfolio(self, inputs: SkillInput) -> str:
        """Recommend portfolio allocation based on age."""
        age = inputs.get("age")
        
        if not age:
            return "❌ Missing required input: age"
        
        result = calculate_portfolio_allocation(age)
        
        response = (
            f"📊 **Portfolio Allocation Recommendation**\n\n"
            f"**Your Age:** {result['age']} years\n\n"
            f"**Suggested Asset Allocation:**\n"
            f"• Equity: {result['equity_percentage']}% (Growth via mutual funds, direct stocks)\n"
            f"• Debt: {result['debt_percentage']}% (Safety via PPF, bonds, fixed deposits)\n"
            f"• Gold: {result['gold_percentage']}% (Hedge against inflation)\n"
            f"• Real Estate: {result['real_estate_percentage']}% (Long-term appreciation)\n\n"
            f"💡 **Rationale:**\n"
            f"• Younger = More equity (time to recover from volatility)\n"
            f"• Older = More debt (capital preservation)\n"
            f"• {result['note']}"
        )
        return response

    def _compare_schemes(self, inputs: SkillInput) -> str:
        """Compare PPF, NPS, and Equity Mutual Funds."""
        annual_contribution = inputs.get("annual_contribution")
        years = inputs.get("years")
        
        if not annual_contribution or not years:
            return "❌ Missing required inputs: annual_contribution, years"
        
        result = scheme_comparison(annual_contribution, years)
        
        response = (
            f"🔄 **Savings Scheme Comparison**\n\n"
            f"**Investment Parameters:**\n"
            f"• Annual Investment: ₹{result['annual_contribution']:,.2f}\n"
            f"• Investment Period: {result['investment_years']} years\n\n"
            f"**Maturity Comparison:**\n"
            f"• **PPF**: ₹{result['schemes']['ppf']['maturity']:,.2f} ({result['schemes']['ppf']['tax_status']})\n"
            f"• **NPS (50-50 Balanced)**: ₹{result['schemes']['nps_balanced']['maturity']:,.2f} ({result['schemes']['nps_balanced']['tax_status']})\n"
            f"• **Equity Mutual Funds**: ₹{result['schemes']['equity_mutual_funds']['maturity']:,.2f} ({result['schemes']['equity_mutual_funds']['tax_status']})\n\n"
            f"**Scheme Details:**\n"
            f"• PPF: Liquidity={result['schemes']['ppf']['liquidity']}, Risk={result['schemes']['ppf']['risk']}\n"
            f"• NPS: Liquidity={result['schemes']['nps_balanced']['liquidity']}, Risk={result['schemes']['nps_balanced']['risk']}\n"
            f"• Equity MF: Liquidity={result['schemes']['equity_mutual_funds']['liquidity']}, Risk={result['schemes']['equity_mutual_funds']['risk']}\n\n"
            f"✅ **Recommendation:**\n"
            f"{result['recommendation']}"
        )
        return response


# CLI Testing (optional)
if __name__ == "__main__":
    skill = IndiaFinancialFreedomSkill()
    
    # Example test: FIRE calculation
    test_input = SkillInput({
        "action": "fire",
        "current_age": 30,
        "target_age": 50,
        "monthly_expenses": 50000,
        "existing_corpus": 500000
    })
    
    print(skill.execute(test_input))
    print("\n" + "="*60 + "\n")
    
    # Example test: Tax calculation
    test_input2 = SkillInput({
        "action": "tax",
        "annual_income": 5000000,
        "deductions": 150000,
        "regime": "new"
    })
    
    print(skill.execute(test_input2))

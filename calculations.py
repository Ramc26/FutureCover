import io
from datetime import date
import pandas as pd

def calculate_age(born):
    """Calculates age based on date of birth."""
    today = date.today()
    return today.year - born.year - ((today.month, born.day) < (born.month, born.day))

def format_indian_currency(n):
    """Formats number to Cr/L format for charts and summaries."""
    if n >= 10000000: return f"₹ {n/10000000:.2f} Cr"
    elif n >= 100000: return f"₹ {n/100000:.2f} L"
    else: return f"₹ {n:,.0f}"

def format_indian_comma(n):
    """Formats number with Indian comma separation (e.g., 1,50,000)."""
    s = str(int(n))
    if len(s) <= 3: return "₹ " + s
    last_three = s[-3:]
    remaining = s[:-3]
    # Reverse, group by 2, join, and reverse back for Indian numbering
    formatted_remaining = ",".join([remaining[max(i-2, 0):i] for i in range(len(remaining), 0, -2)][::-1])
    return f"₹ {formatted_remaining},{last_three}"

def calculate_corpus_needed(monthly_expense, inflation_rate, roi_rate, years, safety_margin_pct=0):
    """
    Calculates the corpus required using the Real Rate of Return method (Capital Drawdown).
    """
    if monthly_expense == 0 or years <= 0:
        return 0
        
    annual_expense = monthly_expense * 12
    
    # Real Rate of Return (r) logic
    # r = (1 + ROI) / (1 + Inflation) - 1
    inf_rate = inflation_rate / 100
    inv_rate = roi_rate / 100
    
    r = ((1 + inv_rate) / (1 + inf_rate)) - 1
    
    # Calculate Corpus using Geometric Series Formula (PV of Growing Annuity)
    if abs(r) < 1e-6: # If ROI == Inflation roughly
        corpus = annual_expense * years
    else:
        # Formula: C = AnnualExpense * [ (1 - (1+r)^-N) / r ] * (1+r)
        # The (1+r) adjustment assumes expenses are incurred at the start of the period
        corpus = annual_expense * ((1 - (1 + r) ** (-years)) / r) * (1 + r)
        
    return corpus * (1 + (safety_margin_pct / 100))

def generate_report(name, age, target_age, salary, expenses, loan, inflation, roi, results_df, rec_amount):
    """Generates a text report for download."""
    buffer = io.StringIO()
    buffer.write("=" * 60 + "\n")
    buffer.write("FUTURECOVER - TERM INSURANCE ANALYSIS REPORT\n")
    buffer.write("=" * 60 + "\n\n")
    buffer.write(f"Name: {name}\n")
    buffer.write(f"Current Age: {age}\n")
    buffer.write(f"Target Coverage Age: {target_age}\n")
    buffer.write(f"Salary: {format_indian_comma(salary)}\n")
    buffer.write(f"Monthly Spend: {format_indian_comma(expenses)}\n")
    buffer.write(f"Outstanding Loan: {format_indian_comma(loan)}\n")
    buffer.write(f"Inflation: {inflation}%\n")
    buffer.write(f"Investment ROI: {roi}%\n\n")
    buffer.write("RECOMMENDATION:\n")
    buffer.write(f"Total Cover Needed: {rec_amount}\n")
    buffer.write("\nBreakdown by Retirement Age Scenarios:\n")
    buffer.write(results_df.to_string(index=False))
    return buffer.getvalue()
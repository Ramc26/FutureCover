import streamlit as st
import pandas as pd
from datetime import date
import calculations as calc
import ui

# --- Page Config ---
st.set_page_config(
    page_title="FutureCover", 
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- Session State ---
if 'intro_done' not in st.session_state:
    st.session_state.intro_done = False

def start_planning():
    st.session_state.intro_done = True
    st.rerun()

def restart_app():
    st.session_state.intro_done = False
    st.rerun()

# --- Apply UI Styles ---
ui.apply_custom_styles()

# --- Main Logic ---
if not st.session_state.intro_done:
    ui.show_intro(start_planning)
else:
    # --- Mobile Note & Header ---
    ui.render_mobile_note()
    st.markdown("<h1>FutureCover 🛡️</h1>", unsafe_allow_html=True)
    st.markdown("""
    <div style="text-align: center; margin-bottom: 20px;">
        Let's figure out the perfect safety net for your family. We use the <b>Expense Replacement Method</b> 
        to calculate the corpus required to maintain your lifestyle until your target retirement age.
    </div>
    """, unsafe_allow_html=True)
    st.divider()

    # --- Sidebar Inputs ---
    with st.sidebar:
        st.header("⚙️ Your Details")
        st.caption("Tell us a bit about yourself so we can crunch the numbers.")
        
        st.subheader("1. Who are you?")
        name = st.text_input("First Name", "", placeholder="e.g. Arjun", help="Just so we can call you by name in the report!")
        
        today = date.today()
        max_dob = date(today.year - 18, today.month, today.day)
        dob = st.date_input("Date of Birth", value=None, min_value=date(1960, 1, 1), max_value=max_dob,
                            help="We need this to know your current age. Must be 18+ years.")
        
        current_age = 0
        if dob:
            current_age = calc.calculate_age(dob)
            st.caption(f"Age: **{current_age} Years**")
            
            st.subheader("2. Protection Goal")
            target_age = st.slider("Cover needed until Age", 
                                   min_value=min(current_age + 5, 50), max_value=85, value=65, step=1,
                                   help="The age until which you want your family to receive financial support (typically retirement age).")
            tenure_years = target_age - current_age
            st.caption(f"Policy Tenure: **{tenure_years} Years**")
        else:
            target_age = 65
            tenure_years = 0
        
        salary = st.number_input("Monthly Take Home Salary (₹)", min_value=0, value=0, step=1000, 
                                 help="Don't worry, we don't store this. It just helps us see if you're spending comfortably.")
        
        loan = st.number_input("Outstanding Loan Amount (₹)", min_value=0, value=0, step=100000, 
                               help="Total remaining amount on Home Loan, Car Loan, or Personal Loans. This is added ON TOP of the expense cover.")

        st.subheader("3. Market Assumptions")
        inflation = st.slider("Expected Inflation (%)", min_value=4.0, max_value=10.0, value=6.0, step=0.5,
                              help="The rate at which costs increase. 6% is standard conservative estimate.")
        roi = st.slider("Expected Investment ROI (%)", min_value=4.0, max_value=12.0, value=6.0, step=0.5,
                        help="The return your family gets if they invest the claim amount (e.g. FD). Conservative estimate is equal to or slightly lower than inflation.")
        
        st.subheader("4. Just in Case")
        safety_margin = st.slider("Extra Safety Buffer (%)", 0, 20, 5, 
                                  help="Add a little extra on top, just to be safe. 5-10% is recommended.")

    # --- Main Content: Expense Inputs ---
    if salary == 0:
        st.info("👋 Hello! Start by filling your **Name, Salary & DOB** in the sidebar. Once done, come back here to enter your expenses.")
        
    st.subheader("💸 Where does the money go?")
    st.caption("Enter your **current** monthly costs. We'll handle the complex math of inflating them over the years.")

    col1, col2 = st.columns([1, 1])
    with col1:
        st.markdown("#### 🏠 The Needs")
        rent = st.number_input("Rent / Maintenance", min_value=0, value=0, step=500, placeholder="0")
        groceries = st.number_input("Groceries & Home", min_value=0, value=0, step=500, placeholder="0")
        utilities = st.number_input("Bills & Utilities", min_value=0, value=0, step=100, placeholder="0")
        travel = st.number_input("Commute & Fuel", min_value=0, value=0, step=500, placeholder="0")
    with col2:
        st.markdown("#### 🍿 The Wants")
        lifestyle = st.number_input("Fun & Dining", min_value=0, value=0, step=500, placeholder="0")
        future_buffer = st.number_input("Medical / Misc", min_value=0, value=0, step=500, placeholder="0")

    total_monthly_expenses = rent + groceries + utilities + travel + lifestyle + future_buffer
    
    # Expense Analysis
    st.divider()
    m_col1, m_col2, m_col3 = st.columns(3)
    with m_col2:
        st.metric(label="Monthly Lifestyle Cost", value=calc.format_indian_comma(total_monthly_expenses))
    with m_col3:
        if salary > 0:
            expense_ratio = (total_monthly_expenses / salary) * 100
            st.write(f"**Burn Rate:** {expense_ratio:.1f}%")
            if expense_ratio > 80: st.progress(min(expense_ratio/100, 1.0), text="⚠️ Spending High")
            elif expense_ratio < 40: st.progress(expense_ratio/100, text="✅ Great Savings")
            else: st.progress(expense_ratio/100, text="ℹ️ Balanced")

    # --- Calculations ---
    if total_monthly_expenses > 0 and salary > 0:
        if total_monthly_expenses > salary:
            st.error(f"⚠️ **Math Error:** Your expenses ({calc.format_indian_comma(total_monthly_expenses)}) are higher than your salary!")
        else:
            # Main Calculation for Target Age
            main_corpus = calc.calculate_corpus_needed(total_monthly_expenses, inflation, roi, tenure_years, safety_margin)
            main_total_cover = main_corpus + loan
            
            # Format strings for UI
            main_cover_fmt = calc.format_indian_currency(main_total_cover)
            expense_corpus_fmt = calc.format_indian_currency(main_corpus)
            loan_fmt = calc.format_indian_currency(loan)
            
            # Show Recommendation Card
            ui.render_recommendation_card(target_age, main_cover_fmt, expense_corpus_fmt, loan_fmt, 
                                       calc.format_indian_comma(total_monthly_expenses), tenure_years, 
                                       inflation, roi, safety_margin)

            # Generate comparison data
            comparison_ages = sorted(list(set([55, 60, 65, 70, 75, target_age])))
            results = []
            for age in comparison_ages:
                t_years = age - current_age
                if t_years > 0:
                    corpus = calc.calculate_corpus_needed(total_monthly_expenses, inflation, roi, t_years, safety_margin)
                    total = corpus + loan
                    results.append({
                        "Target Age": f"Age {age}",
                        "Tenure": f"{t_years} Yrs",
                        "Cover Needed (Raw)": total,
                        "Display Label": calc.format_indian_currency(total),
                        "Is Selected": "Yes" if age == target_age else "No",
                        "Cover Amount Required": calc.format_indian_currency(total) # For table
                    })
            
            df = pd.DataFrame(results)

            # Tabs
            tab1, tab2 = st.tabs(["📈 Visual Insights", "📋 Detailed Breakdown"])
            
            with tab1:
                c1, c2 = st.columns([2, 1])
                with c1:
                    st.plotly_chart(ui.get_bar_chart(df), width='stretch')
                with c2:
                    expense_data = pd.DataFrame({
                        'Category': ['Rent', 'Groceries', 'Bills', 'Travel', 'Lifestyle', 'Medical'],
                        'Amount': [rent, groceries, utilities, travel, lifestyle, future_buffer]
                    })
                    expense_data = expense_data[expense_data['Amount'] > 0]
                    if not expense_data.empty:
                        st.plotly_chart(ui.get_pie_chart(expense_data), width='stretch')
                    else:
                        st.info("Add expenses to see breakdown")
            
            with tab2:
                st.markdown("##### 📊 Detailed Breakdown")
                st.table(df[["Target Age", "Tenure", "Cover Amount Required"]].rename(columns={"Cover Amount Required": "Total Corpus Needed"}))
                
                # Download Report
                st.divider()
                report_text = calc.generate_report(name, current_age, target_age, salary, total_monthly_expenses, loan, inflation, roi, df, main_cover_fmt)
                col1, col2, col3 = st.columns([1, 2, 1])
                with col2:
                    st.download_button("📥 Download Analysis Report", report_text, file_name="FutureCover_Report.txt", width='stretch')

            # Start Over
            st.divider()
            col1, col2, col3 = st.columns([1, 1, 1])
            with col2:
                if st.button("🔄 Start Over", width='stretch'):
                    restart_app()
    else:
        st.markdown("### 💤 Waiting for input...")
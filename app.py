import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import date
import io
import time

# --- Page Config ---
st.set_page_config(
    page_title="FutureCover", 
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"  # Collapsed on mobile for better view
)

# --- Session State for Intro ---
if 'intro_done' not in st.session_state:
    st.session_state.intro_done = False

# --- Custom Styling (Fonts & Footer & Buttons) ---
st.markdown("""
    <style>
        /* Import Custom Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Bitcount+Prop+Double+Ink:wght@100..900&family=Notable&family=Outfit:wght@100..900&family=Pragati+Narrow:wght@400;700&family=Zain:ital,wght@0,200;0,300;0,400;0,700;0,800;0,900;1,300;1,400&display=swap');
        
        /* Base Font */
        html, body, .stApp {
            font-family: 'Outfit', sans-serif;
        }
        
        /* Headings */
        h1 { font-family: 'Notable', sans-serif !important; text-align: center; }
        h2, h3, h4, h5, h6 { font-family: 'Zain', sans-serif !important; letter-spacing: 0.5px; }

        /* Text Elements */
        p, label, input, button, select, textarea, .stMarkdown, .stMetricLabel, .stTooltipHoverTarget {
            font-family: 'Outfit', sans-serif;
        }
        
        /* Metric Values */
        div[data-testid="stMetricValue"] {
            font-family: 'Outfit', sans-serif;
        }
        
        /* Mobile Note Styling */
        .mobile-note {
            background-color: #fff3cd;
            border-left: 4px solid #ffc107;
            padding: 15px;
            margin-bottom: 20px;
            border-radius: 5px;
            font-family: 'Outfit', sans-serif;
            color: #856404;
            animation: slideIn 0.5s ease-out;
        }
        
        @keyframes slideIn {
            from { transform: translateX(-20px); opacity: 0; }
            to { transform: translateX(0); opacity: 1; }
        }
        
        /* Intro Quote Styling */
        .quote-container {
            text-align: center;
            padding: 40px 20px;
            animation: fadeIn 1.5s ease-in;
        }
        
        /* Tool Name in Intro */
        .intro-title {
            font-family: 'Bitcount Prop Double Ink', sans-serif;
            font-size: 3.5rem;
            color: #2c3e50;
            margin-bottom: 20px;
            font-weight: 600;
        }

        /* Hindi Text Font */
        .sanskrit {
            font-family: 'Pragati Narrow', sans-serif;
            font-size: 2.8rem;
            color: #2c3e50;
            font-weight: 700;
            line-height: 1.2;
        }
        
        .english {
            font-family: 'Outfit', sans-serif;
            font-size: 1.2rem;
            color: #7f8c8d;
            margin-top: 15px;
            font-style: italic;
        }

        /* --- Custom Button Styling --- */
        div.stButton > button {
            background: linear-gradient(to right, #2c3e50, #4ca1af);
            color: white;
            border: none;
            padding: 10px 30px;
            font-size: 1.2rem !important;
            border-radius: 50px;
            animation: fadeIn 1.5s ease-in;
            box-shadow: 0 4px 10px rgba(0,0,0,0.1);
            font-family: 'Zain', sans-serif !important;
        }
        
        div.stButton > button:hover {
            transform: translateY(-3px);
            box-shadow: 0 6px 15px rgba(0,0,0,0.2);
            background: linear-gradient(to right, #4ca1af, #2c3e50);
            color: white !important;
            border: none;
        }

        div.stButton > button:active {
            transform: translateY(1px);
        }
        
        @keyframes fadeIn {
            0% { opacity: 0; }
            100% { opacity: 1; }
        }

        /* Footer */
        .footer {
            position: fixed;
            left: 0;
            bottom: 0;
            width: 100%;
            background-color: #f8f9fa;
            color: #6c757d;
            text-align: center;
            padding: 10px;
            font-size: 1.1rem;
            font-family: 'Zain', sans-serif;
            border-top: 1px solid #e9ecef;
            z-index: 9999;
            box-shadow: 0px -2px 5px rgba(0,0,0,0.05);
        }
    </style>
    
    <div class="footer">
        Made with 💻 & ☕ by <b><a href="https://ramc26.github.io/RamTechSuite" target="_blank" style="text-decoration:none; color: #6c757d;">Ram Bikkina</a></b> | <i>"Because money doesn't grow on trees, but inflation sure does!"</i> 🌳💸
    </div>
""", unsafe_allow_html=True)

# --- Helper Functions ---
def calculate_age(born):
    today = date.today()
    return today.year - born.year - ((today.month, born.day) < (born.month, born.day))

def format_indian_currency(n):
    if n >= 10000000: return f"₹ {n/10000000:.2f} Cr"
    elif n >= 100000: return f"₹ {n/100000:.2f} L"
    else: return f"₹ {n:,.0f}"

def format_indian_comma(n):
    s = str(int(n))
    if len(s) <= 3: return "₹ " + s
    last_three = s[-3:]
    remaining = s[:-3]
    formatted_remaining = ",".join([remaining[max(i-2, 0):i] for i in range(len(remaining), 0, -2)][::-1])
    return f"₹ {formatted_remaining},{last_three}"

def calculate_corpus_needed(monthly_expense, inflation_rate, roi_rate, years, safety_margin_pct=0):
    if monthly_expense == 0 or years <= 0:
        return 0
        
    annual_expense = monthly_expense * 12
    
    # Real Rate of Return (r) logic
    # r = (1 + ROI) / (1 + Inflation) - 1
    # This adjusts the nominal investment return for inflation.
    r = ((1 + roi_rate/100) / (1 + inflation_rate/100)) - 1
    
    # Calculate Corpus using Geometric Series Formula (PV of Growing Annuity)
    if abs(r) < 1e-6: # If ROI == Inflation
        corpus = annual_expense * years
    else:
        # Standard Formula: C = (Expense * (1 - (1+r)^-N) / r) * (1+r)
        # The (1+r) multiplier adjusts for payments at the start of the period (Annuity Due)
        corpus = annual_expense * ((1 - (1 + r) ** (-years)) / r) * (1 + r)
        
    return corpus * (1 + (safety_margin_pct / 100))

def generate_report(name, age, target_age, salary, expenses, loan, inflation, roi, results_df, rec_amount):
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

# --- Intro Animation Page ---
def show_intro():
    st.markdown("""
        <div class='quote-container'>
            <div class='intro-title'>FutureCover</div>
            <div class='sanskrit'>आपदर्थं धनं रक्षेद्दारान् रक्षेद्धनैरपि ।</div>
            <div class='english'>"One should save money to prepare for future calamities;<br>however, one must protect their family even if it means sacrificing that accumulated wealth."<br>- Chanakya Niti (1.6)</div>
            <br><br>
            <p style="font-size: 1.1rem; color: #555;">
                True wealth is the security of your loved ones.<br>
                Let's plan today to ensure they remain protected tomorrow.
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1,1,1])
    with col2:
        if st.button("👉 Start Planning", width='stretch'):
            st.session_state.intro_done = True
            st.rerun()
    
     # Brief info about the tool
    st.markdown("""
    <div style="margin-top: 50px; padding: 25px; background-color: #f8f9fa; border-radius: 15px; text-align: center; border: 1px solid #e9ecef; animation: fadeIn 1.5s ease-in;">
        <h4 style="font-family: 'Zain', sans-serif; color: #2c3e50;"><u>What This Tool Does</u></h4>
        <div style="display: flex; justify-content: center; flex-wrap: wrap; gap: 20px; margin-top: 15px;">
            <div style="flex: 1; min-width: 200px; padding: 15px;">
                <div style="font-size: 2rem;">📊</div>
                <div><b>Calculates</b> inflation-adjusted financial needs</div>
            </div>
            <div style="flex: 1; min-width: 200px; padding: 15px;">
                <div style="font-size: 2rem;">🛡️</div>
                <div><b>Determines</b> ideal term insurance coverage</div>
            </div>
            <div style="flex: 1; min-width: 200px; padding: 15px;">
                <div style="font-size: 2rem;">📈</div>
                <div><b>Provides</b> visual insights for better planning</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# --- Main Application ---
def main_app():
    # Mobile-friendly sidebar instruction
    st.markdown("""
    <div class="mobile-note">
        💡 <b>Quick start:</b> Fill in your personal details in the sidebar first! <br>
        <span style="font-size:0.9em">(Click the <b>></b> arrow in the top-left if hidden)</span>
    </div>
    """, unsafe_allow_html=True)

    # --- Header ---
    st.markdown("<h1>FutureCover 🛡️</h1>", unsafe_allow_html=True)
    st.markdown("""
    <div style="text-align: center; margin-bottom: 20px;">
        Let's figure out the perfect safety net for your family. We use the <b>Expense Replacement Method</b> 
        to calculate the corpus required to maintain your lifestyle until your target retirement age.
    </div>
    """, unsafe_allow_html=True)
    st.divider()

    # --- Sidebar: Configuration ---
    with st.sidebar:
        st.header("⚙️ Your Details")
        st.caption("Tell us a bit about yourself so we can crunch the numbers.")
        
        st.subheader("1. Who are you?")
        name = st.text_input("First Name", "", placeholder="e.g. Arjun", help="Just so we can call you by name in the report!")
        
        # Age validation logic: Ensure user is at least 18
        today = date.today()
        max_dob = date(today.year - 18, today.month, today.day)
        dob = st.date_input("Date of Birth", value=None, min_value=date(1960, 1, 1), max_value=max_dob,
                            help="We need this to know your current age. Must be 18+ years.")
        
        current_age = 0
        if dob:
            current_age = calculate_age(dob)
            st.caption(f"Age: **{current_age} Years**")
            
            # Dynamic Target Age Slider
            st.subheader("2. Protection Goal")
            target_age = st.slider("Cover needed until Age", 
                                   min_value=min(current_age + 5, 50), 
                                   max_value=85, 
                                   value=65, 
                                   step=1,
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

    # --- Main Area: Expense Inputs ---
    
    # --- CHECK: If user hasn't filled basics, show friendly prompt ---
    if salary == 0:
        st.info("👋 Hello! Start by filling your **Name, Salary & DOB** in the sidebar. Once done, come back here to enter your expenses.")
        
    st.subheader("💸 Where does the money go?")
    st.caption("Enter your **current** monthly costs. We'll handle the complex math of inflating them over the years.")

    col_essentials, col_lifestyle = st.columns([1, 1])

    with col_essentials:
        st.markdown("#### 🏠 The Needs")
        rent = st.number_input("Rent / Maintenance", min_value=0, value=0, step=500, placeholder="0",
                               help="Roof over the head. Include society charges if you own the place.")
        groceries = st.number_input("Groceries & Home", min_value=0, value=0, step=500, placeholder="0",
                                    help="Food, milk, cleaning stuff - the daily essentials.")
        utilities = st.number_input("Bills & Utilities", min_value=0, value=0, step=100, placeholder="0",
                                    help="Power, Water, WiFi, Mobile bills.")
        travel = st.number_input("Commute & Fuel", min_value=0, value=0, step=500, placeholder="0",
                                 help="Petrol, Metro, Cabs to work.")

    with col_lifestyle:
        st.markdown("#### 🍿 The Wants")
        lifestyle = st.number_input("Fun & Dining", min_value=0, value=0, step=500, placeholder="0",
                                    help="Weekend pizzas, movies, Netflix, shopping sprees.")
        future_buffer = st.number_input("Medical / Misc", min_value=0, value=0, step=500, placeholder="0",
                                        help="Medicines, doctor visits, or that random Amazon purchase.")
        
    total_monthly_expenses = rent + groceries + utilities + travel + lifestyle + future_buffer
    
    # Expense Metric
    st.divider()
    m_col1, m_col2, m_col3 = st.columns(3)
    
    with m_col2:
        if total_monthly_expenses > 0:
            st.metric(label="Monthly Lifestyle Cost", value=format_indian_comma(total_monthly_expenses), help="This is what your family needs every month to live comfortably.")
        else:
            st.metric(label="Monthly Lifestyle Cost", value="₹ 0", help="Fill in the boxes above!")
    
    with m_col3:
        if salary > 0:
            expense_ratio = (total_monthly_expenses / salary) * 100
            st.write(f"**Burn Rate:** {expense_ratio:.1f}%")
            if expense_ratio > 80:
                st.progress(min(expense_ratio/100, 1.0), text="⚠️ Whoa! Spending is high.")
            elif expense_ratio < 40:
                st.progress(expense_ratio/100, text="✅ Great savings!")
            else:
                st.progress(expense_ratio/100, text="ℹ️ Balanced.")

    # --- Calculation & Logic ---
    if total_monthly_expenses == 0:
        st.markdown("### 💤 Waiting for your inputs...")
        st.write("Go ahead, fill in your expenses above and see the magic happen.")
    elif total_monthly_expenses > salary and salary > 0:
        st.error(f"⚠️ **Math Error:** Your expenses ({format_indian_comma(total_monthly_expenses)}) are higher than your salary! Are you sure?")
    else:
        # Calculate for the specific target age first
        main_corpus = calculate_corpus_needed(total_monthly_expenses, inflation, roi, tenure_years, safety_margin)
        main_total_cover = main_corpus + loan
        main_cover_fmt = format_indian_currency(main_total_cover)
        
        expense_corpus_fmt = format_indian_currency(main_corpus)
        loan_fmt = format_indian_currency(loan)

        # Generate data for comparative chart (Standard Retirement Ages)
        # We'll show +/- 5 years around target, or standard 55, 60, 65, 70
        comparison_ages = sorted(list(set([55, 60, 65, 70, 75, target_age])))
        results = []

        for age in comparison_ages:
            t_years = age - current_age
            if t_years > 0:
                corpus = calculate_corpus_needed(total_monthly_expenses, inflation, roi, t_years, safety_margin)
                total = corpus + loan
                results.append({
                    "Target Age": f"Age {age}",
                    "Tenure": f"{t_years} Yrs",
                    "Expense Corpus": corpus,
                    "Loan Add-on": loan,
                    "Cover Needed (Raw)": total,
                    "Cover Amount Required": format_indian_currency(total),
                    "Is Selected": "Yes" if age == target_age else "No"
                })

        df = pd.DataFrame(results)

        # --- Dashboard Results ---
        st.markdown(f"""### 📊 Analysis for <b style='color: #C04657;'>{name if name else 'You'}</b>""", unsafe_allow_html=True)
        
        # 1. Top Level Recommendation
        st.markdown(f"""
        <div style="background-color: #d4edda; padding: 25px; border-radius: 15px; border: 1px solid #c3e6cb; color: #155724; text-align: center; margin-bottom: 25px; animation: fadeIn 1s ease-in;">
            <h3 style="margin:0; font-family: 'Zain', sans-serif;">Smart Recommendation (Until Age {target_age})</h3>
            <h1 style="margin:0; font-size: 3.5em; font-family: 'Outfit', sans-serif;">{main_cover_fmt}</h1>
            <p style="margin:0; font-family: 'Outfit', sans-serif; margin-top: 10px;">
                <b>{expense_corpus_fmt}</b> for expenses + <b>{loan_fmt}</b> for loans
            </p>
            <p style="margin:0; font-size: 0.9em; margin-top: 5px;">
                Replaces <b>{format_indian_comma(total_monthly_expenses)}/mo</b> for <b>{tenure_years} years</b><br>
                (assuming <b>{roi}%</b> investment return & <b>{inflation}%</b> inflation)
            </p>
            <small style="font-family: 'Outfit', sans-serif; opacity: 0.8;">Includes {safety_margin}% safety cushion</small>
        </div>
        """, unsafe_allow_html=True)

        # 2. Tabs for Charts and Data
        tab1, tab2 = st.tabs(["📈 Visual Insights", "📋 Detailed Breakdown"])

        with tab1:
            col_chart, col_pie = st.columns([2, 1])
            
            with col_chart:
                # Custom Green Gradient for Bar Chart
                df['Display Label'] = df['Cover Needed (Raw)'].apply(lambda x: format_indian_currency(x))
                
                # Dynamic Green Colors - Highlight the selected age
                colors = []
                for idx, row in df.iterrows():
                    if row['Is Selected'] == 'Yes':
                        colors.append('#2E865F') # Darker distinct green for selected
                    else:
                        colors.append('#A2D9CE') # Lighter green for others

                fig = px.bar(
                    df, x="Target Age", y="Cover Needed (Raw)", text="Display Label",
                    labels={"Target Age": "Protection Until", "Cover Needed (Raw)": "Total Cover (₹)"}
                )
                fig.update_traces(marker_color=colors, textposition='outside', marker_line_color='rgb(8,48,107)', marker_line_width=1.5)
                fig.update_layout(
                    plot_bgcolor="rgba(0,0,0,0)", 
                    yaxis_showgrid=True, 
                    yaxis_gridcolor='LightGray', 
                    height=450, 
                    margin=dict(t=30, b=0), 
                    font=dict(family="Outfit, sans-serif"),
                    title="Required Cover vs Retirement Age"
                )
                st.plotly_chart(fig, width='stretch')

            with col_pie:
                # Pie Chart for Expense Breakdown
                expense_data = {
                    'Category': ['Rent', 'Groceries', 'Bills', 'Travel', 'Lifestyle', 'Medical'],
                    'Amount': [rent, groceries, utilities, travel, lifestyle, future_buffer]
                }
                expense_df = pd.DataFrame(expense_data)
                expense_df = expense_df[expense_df['Amount'] > 0]
                
                if not expense_df.empty:
                    fig_pie = px.pie(expense_df, values='Amount', names='Category', title='Spend Breakdown', 
                                     color_discrete_sequence=px.colors.sequential.Greens_r, hole=0.4)
                    fig_pie.update_layout(font=dict(family="Outfit, sans-serif"), margin=dict(t=40, b=0, l=0, r=0))
                    st.plotly_chart(fig_pie, width='stretch')
                else:
                    st.info("Add expenses to see breakdown")

        with tab2:
            st.markdown("##### 🎯 Why this amount?")
            if current_age > 0:
                if tenure_years >= 30:
                    st.info(f"💡 You have a long horizon ({tenure_years} years). Inflation has a massive impact over this period, which is why the cover amount might look high compared to today's costs.")
                elif tenure_years < 15:
                    st.info(f"💡 With a shorter horizon ({tenure_years} years), your investment return (ROI) plays a big role in keeping the required corpus lower.")
            
            st.markdown("##### 📊 Detailed Breakdown")
            display_df = df[["Target Age", "Tenure", "Cover Amount Required"]].rename(columns={"Cover Amount Required": "Total Corpus Needed"})
            st.table(display_df)
            
            # Pro Tips
            st.markdown("##### 💡 Pro Tips")
            tips = [
                "This tool uses the **Real Rate of Return** method (adjusting for both Inflation and Investment returns).",
                "If **ROI < Inflation**, your required cover increases significantly to combat purchasing power loss.",
                "Outstanding loans are added directly to the corpus as they are immediate liabilities.",
                "Review this number every 3-5 years as your lifestyle changes."
            ]
            for tip in tips:
                st.write(f"• {tip}")

            # Download Section
            st.divider()
            report_text = generate_report(name if name else "User", current_age, target_age, salary, total_monthly_expenses, loan, inflation, roi, display_df, main_cover_fmt)
            
            c1, c2, c3 = st.columns([1, 2, 1])
            with c2:
                st.download_button(
                    label="📥 Download Full Analysis Report", 
                    data=report_text, 
                    file_name=f"FutureCover_Report.txt", 
                    mime="text/plain",
                    width='stretch'
                )
        
        # Start Over Button
        st.divider()
        rb1, rb2, rb3 = st.columns([1, 1, 1])
        with rb2:
            if st.button("🔄 Start Over", width='stretch'):
                st.session_state.intro_done = False
                st.rerun()

# --- App Flow Control ---
if not st.session_state.intro_done:
    show_intro()
else:
    main_app()
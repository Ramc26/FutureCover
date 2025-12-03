import streamlit as st
import plotly.express as px
import pandas as pd

def apply_custom_styles():
    """Injects custom CSS for fonts, buttons, and layout."""
    st.markdown("""
    <style>
        /* Import Custom Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Bitcount+Prop+Double+Ink:wght@100..900&family=Notable&family=Outfit:wght@100..900&family=Pragati+Narrow:wght@400;700&family=Zain:ital,wght@0,200;0,300;0,400;0,700;0,800;0,900;1,300;1,400&display=swap');
        
        /* Base Font */
        html, body, .stApp { font-family: 'Outfit', sans-serif; }
        
        /* Headings */
        h1 { font-family: 'Notable', sans-serif !important; text-align: center; }
        h2, h3, h4, h5, h6 { font-family: 'Zain', sans-serif !important; letter-spacing: 0.5px; }

        /* Text Elements */
        p, label, input, button, select, textarea, .stMarkdown, .stMetricLabel { font-family: 'Outfit', sans-serif; }
        
        /* Intro Quote Styling */
        .quote-container { text-align: center; padding: 40px 20px; animation: fadeIn 2s ease-in; }
        .intro-title { font-family: 'Bitcount Prop Double Ink', sans-serif; font-size: 3.5rem; color: #2c3e50; margin-bottom: 20px; font-weight: 600; }
        .sanskrit { font-family: 'Pragati Narrow', sans-serif; font-size: 2.8rem; color: #2c3e50; font-weight: 700; line-height: 1.2; }
        .english { font-family: 'Outfit', sans-serif; font-size: 1.2rem; color: #7f8c8d; margin-top: 15px; font-style: italic; }

        /* Custom Button */
        div.stButton > button {
            background: linear-gradient(to right, #2c3e50, #4ca1af);
            color: white; border: none; padding: 10px 30px;
            font-size: 1.2rem !important; border-radius: 50px;
            transition: all 0.3s ease; box-shadow: 0 4px 10px rgba(0,0,0,0.1);
            font-family: 'Zain', sans-serif !important;
        }
        div.stButton > button:hover {
            transform: translateY(-3px); box-shadow: 0 6px 15px rgba(0,0,0,0.2);
            background: linear-gradient(to right, #4ca1af, #2c3e50); color: white !important; border: none;
        }
        
        @keyframes fadeIn { 0% { opacity: 0; } 100% { opacity: 1; } }

        /* Mobile Note */
        .mobile-note {
            background-color: #fff3cd; border-left: 4px solid #ffc107;
            padding: 15px; margin-bottom: 20px; border-radius: 5px;
            font-family: 'Outfit', sans-serif; color: #856404;
        }
        
        /* Footer */
        .footer {
            position: fixed; left: 0; bottom: 0; width: 100%;
            background-color: #f8f9fa; color: #6c757d; text-align: center;
            padding: 10px; font-size: 1.1rem; font-family: 'Zain', sans-serif;
            border-top: 1px solid #e9ecef; z-index: 9999;
        }
    </style>
    <div class="footer">
        Made with 💻 & ☕ by <b><a href="https://ramc26.github.io/RamTechSuite" target="_blank" style="text-decoration:none; color: #6c757d;">Ram Bikkina</a></b> | <i>"Because money doesn't grow on trees, but inflation sure does!"</i> 🌳💸
    </div>
    """, unsafe_allow_html=True)

def show_intro(on_click_callback):
    """Displays the intro animation and quote."""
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
            on_click_callback()
    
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

def render_mobile_note():
    st.markdown("""
    <div class="mobile-note">
        💡 <b>Quick start:</b> Fill in your personal details in the sidebar first! <br>
        <span style="font-size:0.9em">(Click the <b>></b> arrow in the top-left if hidden)</span>
    </div>
    """, unsafe_allow_html=True)

def render_recommendation_card(target_age, main_cover_fmt, expense_corpus_fmt, loan_fmt, monthly_expenses_str, tenure_years, inflation, roi, safety_margin):
    st.markdown(f"""
    <div style="background-color: #d4edda; padding: 25px; border-radius: 15px; border: 1px solid #c3e6cb; color: #155724; text-align: center; margin-bottom: 25px; animation: fadeIn 1s ease-in;">
        <h3 style="margin:0; font-family: 'Zain', sans-serif;">Smart Recommendation (Until Age {target_age})</h3>
        <h1 style="margin:0; font-size: 3.5em; font-family: 'Outfit', sans-serif;">{main_cover_fmt}</h1>
        <p style="margin:0; font-family: 'Outfit', sans-serif; margin-top: 10px;">
            <b>{expense_corpus_fmt}</b> for expenses + <b>{loan_fmt}</b> for loans
        </p>
        <p style="margin:0; font-size: 0.9em; margin-top: 5px;">
            Replaces <b>{monthly_expenses_str}/mo</b> for <b>{tenure_years} years</b><br>
            (assuming <b>{roi}%</b> investment return & <b>{inflation}%</b> inflation)
        </p>
        <small style="font-family: 'Outfit', sans-serif; opacity: 0.8;">Includes {safety_margin}% safety cushion</small>
    </div>
    """, unsafe_allow_html=True)

def get_bar_chart(df):
    """Generates the comparison bar chart."""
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
    return fig

def get_pie_chart(expense_df):
    """Generates the expense breakdown pie chart."""
    fig_pie = px.pie(expense_df, values='Amount', names='Category', title='Spend Breakdown', 
                     color_discrete_sequence=px.colors.sequential.Greens_r, hole=0.4)
    fig_pie.update_layout(font=dict(family="Outfit, sans-serif"), margin=dict(t=40, b=0, l=0, r=0))
    return fig_pie
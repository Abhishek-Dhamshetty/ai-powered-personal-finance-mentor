import streamlit as st
import plotly.graph_objects as go

from utils import *
from risk_engine import *
from allocation import *
from decision_engine import *
from simulation import *
from impact import *
from goal_engine import *
from charts import *
from ai_engine import generate_ai_advice

from fire_planner import calculate_fire_plan
from tax_engine import calculate_tax
from portfolio_xray import analyze_portfolio

st.set_page_config(page_title="AI Financial Decision System", layout="wide")

# ---------------- PREMIUM UI ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background: linear-gradient(180deg, #0b0f19 0%, #0f172a 100%);
    color: #e5e7eb;
}

.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}

h1 {
    color: #ffffff;
    font-weight: 600;
}

.section-title {
    margin-top: 35px;
    font-size: 18px;
    font-weight: 500;
    color: #60a5fa;
}

.card {
    background: linear-gradient(145deg, #111827, #0f172a);
    border: 1px solid #1f2937;
    padding: 18px;
    border-radius: 14px;
    margin-bottom: 14px;
    transition: all 0.25s ease;
}

.card:hover {
    border-color: #3b82f6;
    box-shadow: 0 10px 25px rgba(59,130,246,0.25);
    transform: translateY(-3px);
}

.metric {
    font-size: 26px;
    font-weight: 600;
    color: #38bdf8;
}

.small-text {
    color: #94a3b8;
    font-size: 13px;
}

.row {
    display: flex;
    justify-content: space-between;
    font-size: 15px;
    margin-top: 6px;
}

input {
    background-color: #020617 !important;
    border: 1px solid #1f2937 !important;
    color: #ffffff !important;
}

.stButton>button {
    background: linear-gradient(135deg, #2563eb, #7c3aed);
    color: white;
    border-radius: 10px;
    padding: 10px 22px;
    border: none;
    font-weight: 500;
}

.stButton>button:hover {
    transform: scale(1.05);
    box-shadow: 0 6px 20px rgba(124,58,237,0.4);
}

.card {
    animation: fadeIn 0.4s ease-in-out;
}

@keyframes fadeIn {
    from {opacity: 0; transform: translateY(10px);}
    to {opacity: 1; transform: translateY(0);}
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("<h1>AI Financial Decision System</h1>", unsafe_allow_html=True)
st.markdown("<div class='small-text'>AI-powered financial intelligence and decision guidance</div>", unsafe_allow_html=True)

# ---------------- INPUT ----------------
st.markdown("<div class='section-title'>Financial Profile</div>", unsafe_allow_html=True)

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    income = st.number_input("Income", min_value=0.0)
with col2:
    expenses = st.number_input("Expenses", min_value=0.0)
with col3:
    savings = st.number_input("Savings", min_value=0.0)
with col4:
    emi = st.number_input("EMI", min_value=0.0)
with col5:
    age = st.number_input("Age", min_value=18, max_value=60, value=25)

insurance = st.toggle("Insurance Coverage")

col6, col7, col8, col9 = st.columns(4)

with col6:
    deductions = st.number_input("Deductions", value=50000.0)
with col7:
    equity = st.number_input("Equity", value=0.0)
with col8:
    debt = st.number_input("Debt", value=0.0)
with col9:
    gold = st.number_input("Gold", value=0.0)

# ---------------- GOALS ----------------
st.markdown("<div class='section-title'>Goals</div>", unsafe_allow_html=True)

num_goals = st.number_input("Number of Goals", min_value=1, max_value=5)

goals = []
for i in range(num_goals):
    col1, col2, col3 = st.columns(3)

    with col1:
        name = st.text_input(f"Goal {i+1} Name", key=f"name{i}")
    with col2:
        amount = st.number_input(f"Target (₹)", key=f"amount{i}")
    with col3:
        years = st.number_input(f"Years", key=f"years{i}")

    goals.append({"name": name, "amount": amount, "years": years})

# ---------------- ANALYZE ----------------
if st.button("Analyze Financial Plan"):

    savings_r = savings_ratio(income, expenses)
    debt_r = debt_ratio(emi, income)
    emergency_m = emergency_fund(savings, expenses)

    score = calculate_score(savings_r, debt_r, emergency_m)

    st.markdown("<div class='section-title'>Financial Health</div>", unsafe_allow_html=True)

    st.markdown("<div style='background:#ffffff;padding:20px;border-radius:14px;'>", unsafe_allow_html=True)

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        number={'suffix': "/100", 'font': {'color': "#000"}},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "#3b82f6"},
            'steps': [
                {'range': [0, 40], 'color': "#ef4444"},
                {'range': [40, 70], 'color': "#facc15"},
                {'range': [70, 100], 'color': "#22c55e"}
            ]
        }
    ))

    fig.update_layout(paper_bgcolor="white")
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    # ✅ UPDATED RISK ANALYSIS (WHITE TEXT)
    risks = evaluate_risks(emergency_m, debt_r, insurance, income, expenses)
    st.markdown("<div class='section-title'>Risk Analysis</div>", unsafe_allow_html=True)

    for r in risks:
        st.markdown(f"""
        <div class='card' style="color:#e5e7eb">
        <b style="color:#f87171">{r['type']} Risk</b><br>
        {r['reason']}<br>
        <span class='small-text'>{r['impact']}</span>
        </div>
        """, unsafe_allow_html=True)

    # ✅ UPDATED ALLOCATION (WHITE TEXT)
    surplus = income - expenses
    optimized = optimal_allocation(surplus, debt_r, emergency_m)

    st.markdown("<div class='section-title'>Optimized Allocation</div>", unsafe_allow_html=True)

    for k, v in optimized.items():
        st.markdown(f"""
        <div class='card' style="color:#e5e7eb">
            <div class='row'>
                <span>{k}</span>
                <span style="color:#22c55e">₹{int(v)}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # GRAPH (UNCHANGED)
    st.markdown("<div class='section-title'>Allocation Comparison</div>", unsafe_allow_html=True)
    current = {"Spending": expenses, "Debt": emi, "Savings": savings}
    fig2 = allocation_comparison_chart(current, optimized)
    st.plotly_chart(fig2, use_container_width=True)

    # REST UNCHANGED (already white)
    decision, reasons = decision_engine(emergency_m, debt_r, insurance)

    st.markdown("<div class='section-title'>Decision Outcome</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='card'><b style='color:#f87171'>{decision}</b></div>", unsafe_allow_html=True)

    for r in reasons:
        st.markdown(f"<div class='small-text'>• {r}</div>", unsafe_allow_html=True)

    goal_analysis = analyze_goals(goals, optimized.get("Investment", 0))

    st.markdown("<div class='section-title'>Goal Evaluation</div>", unsafe_allow_html=True)

    for g in goal_analysis:
        color = "#22c55e" if "Achievable" in g["status"] else "#f87171"

        st.markdown(f"""
        <div class='card'>
        <b style="color:#93c5fd">{g['goal']}</b><br>
        <span style="color:#e5e7eb">Target: ₹{g['target']}</span><br>
        <span style="color:#e5e7eb">Achievable: ₹{g['achievable']}</span><br>
        <span style="color:{color}">{g['status']}</span>
        </div>
        """, unsafe_allow_html=True)

    # FIRE / TAX / PORTFOLIO already white (kept same)
    st.markdown("<div class='section-title'>FIRE Plan</div>", unsafe_allow_html=True)
    fire = calculate_fire_plan(age, income, expenses, savings)
    st.markdown(f"<div class='card' style='color:#e5e7eb'>Years Left: {fire['years_left']}<br>Corpus: ₹{fire['fire_corpus']}<br>SIP: ₹{fire['monthly_sip']}</div>", unsafe_allow_html=True)

    st.markdown("<div class='section-title'>Tax Analysis</div>", unsafe_allow_html=True)
    tax = calculate_tax(income * 12, deductions)
    st.markdown(f"<div class='card' style='color:#e5e7eb'>Old: ₹{tax['old_tax']}<br>New: ₹{tax['new_tax']}<br>Best: {tax['best']}</div>", unsafe_allow_html=True)

    st.markdown("<div class='section-title'>Portfolio X-Ray</div>", unsafe_allow_html=True)
    portfolio = analyze_portfolio({"Equity": equity, "Debt": debt, "Gold": gold})
    st.markdown(f"<div class='card' style='color:#e5e7eb'>Total: ₹{portfolio['total']}<br>Diversification: {portfolio['diversification']}<br>Allocation: {portfolio['allocation']}</div>", unsafe_allow_html=True)

    future = simulate_growth(3000)
    impact = calculate_impact(risks, future)

    st.markdown("<div class='section-title'>Impact Summary</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='card' style='color:#e5e7eb'>Risk Cost: ₹{impact['risk_penalty']}<br>Opportunity Loss: ₹{impact['investment_loss']}<br><b style='color:#f87171'>Total Impact: ₹{impact['total_loss']}</b></div>", unsafe_allow_html=True)

    st.markdown("<div class='section-title'>AI Advisor</div>", unsafe_allow_html=True)

    ai_response = generate_ai_advice(
        {"income": income, "expenses": expenses, "savings": savings, "emi": emi},
        {"score": score, "risks": risks, "allocation": optimized, "impact": impact},
        goals
    )

    st.markdown(f"<div class='card' style='color:#e5e7eb'>{ai_response}</div>", unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("<div class='small-text'> Financial Decision Intelligence System</div>", unsafe_allow_html=True)
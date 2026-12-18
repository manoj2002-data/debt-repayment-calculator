# Project 2: Debt Repayment Calculator for Nepali Students
# By Manoj Chaudhary - BCA | MCA Ongoing
# Tech: Python, Streamlit, Pandas

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Debt Calculator - Manoj", page_icon="💰")

st.title("💰 Debt Repayment Calculator")
st.subheader("For Nepali Students & Migrant Workers")
st.write("Made by Manoj Chaudhary | BCA | Aspiring Data Engineer")
st.write("This tool shows the REAL cost of an education loan, so families don't get cheated by agents.")

st.divider()

# Inputs
col1, col2 = st.columns(2)
with col1:
    loan = st.number_input("Loan Amount (NPR)", min_value=100000, max_value=5000000, value=2000000, step=100000)
    rate = st.slider("Interest Rate % per year", 4.0, 16.0, 7.0, 0.5)
with col2:
    years = st.slider("Loan Duration (Years)", 1, 20, 10)
    monthly_income = st.number_input("Family Monthly Income (NPR)", min_value=20000, max_value=500000, value=80000, step=5000)

# Calculation
monthly_rate = rate / 100 / 12
months = years * 12
emi = loan * monthly_rate * (1 + monthly_rate)**months / ((1 + monthly_rate)**months - 1)
total_pay = emi * months
total_interest = total_pay - loan

st.divider()
st.subheader("📊 Your Result")

c1, c2, c3 = st.columns(3)
c1.metric("Monthly EMI", f"Rs {emi:,.0f}")
c2.metric("Total Interest", f"Rs {total_interest:,.0f}")
c3.metric("Total You Will Pay", f"Rs {total_pay:,.0f}")

# Warning - This is the important part for Erasmus story
emi_percent = (emi / monthly_income) * 100
if emi_percent > 50:
    st.error(f"⚠️ DANGER: Your EMI is {emi_percent:.1f}% of your family income. Bank will likely REJECT this loan. Try a smaller loan or longer duration.")
elif emi_percent > 30:
    st.warning(f"⚠️ CAUTION: Your EMI is {emi_percent:.1f}% of income. This is risky. Try to keep EMI below 30%.")
else:
    st.success(f"✅ SAFE: Your EMI is {emi_percent:.1f}% of income. This loan is manageable.")

# Chart
st.subheader("📈 Where Does Your Money Go?")
fig, ax = plt.subplots()
ax.pie([loan, total_interest], labels=['Loan Amount', 'Interest to Bank'], autopct='%1.1f%%', colors=['#1a4d2e', '#d4af37'])
ax.set_title('Loan vs Interest')
st.pyplot(fig)

# Month-by-month table
st.subheader("📅 Year-by-Year Breakdown")
data = []
remaining = loan
for y in range(1, years + 1):
    interest_year = remaining * (rate/100)
    principal_year = emi * 12 - interest_year
    remaining = remaining - principal_year
    if remaining < 0:
        remaining = 0
    data.append({"Year": y, "EMI Paid in Year": round(emi*12), "Interest Paid": round(interest_year), "Remaining Loan": round(remaining)})

df = pd.DataFrame(data)
st.dataframe(df, use_container_width=True)

st.divider()
st.write("**Why I built this:** After my BCA, my family faced study debt. I saw many Nepali families take loans without understanding EMI and interest. This calculator helps them see the real cost before signing.")
st.write("**GitHub:** github.com/manoj2002-data | **Portfolio:** manoj-chaudhary.com.np")
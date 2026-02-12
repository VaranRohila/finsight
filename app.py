
import streamlit as st
import matplotlib.pyplot as plt
import os
from dotenv import load_dotenv, find_dotenv
from agents import FinancialAnalystAgent, ReportingAgent

# Load environment variables
load_dotenv(find_dotenv())

# Page Config
st.set_page_config(page_title="FinSight-Analyst", page_icon="📈", layout="wide")

# Header
st.title("📈 FinSight-Analyst")
st.markdown("**Autonomous Investment Research Agent**")
st.caption("Powered by LangChain & OpenAI GPT-4o")

# Analysis Logic
if "analyst" not in st.session_state:
    st.session_state.analyst = FinancialAnalystAgent()
if "reporter" not in st.session_state:
    st.session_state.reporter = ReportingAgent()

# Inputs
col1, col2 = st.columns([1, 3])
with col1:
    ticker = st.text_input("Enter Stock Ticker (e.g., TSLA, AAPL)", "TSLA").upper()
    analyze_btn = st.button("Generate Analysis Report", type="primary")

if analyze_btn:
    with st.spinner(f"Agents analyzing {ticker}... (Gathering Data -> Reasoning -> Reporting)"):
        try:
            # Run Analysis
            analysis_result, prices, ratios, news = st.session_state.analyst.analyze_stock(ticker)
            report_text = st.session_state.reporter.generate_report(analysis_result, ticker)
            
            # 1. Metric Overview
            st.divider()
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Recommendation", analysis_result.sentiment, delta_color="normal" if analysis_result.sentiment == "Neutral" else ("off" if analysis_result.sentiment == "Bearish" else "inverse"))
            m2.metric("Target Price", f"${analysis_result.price_target}")
            m3.metric("P/E Ratio", ratios["P/E Ratio"])
            m4.metric("Debt-to-Equity", ratios["Debt-to-Equity"])
            
            # 2. Charts & Report
            c1, c2 = st.columns([2, 1])
            
            with c1:
                st.subheader("Investment Memo")
                st.markdown(report_text)
                
                st.subheader("Key Drivers")
                for driver in analysis_result.key_drivers:
                    st.success(f"✅ {driver}")
                
                st.subheader("Risk Factors")
                for risk in analysis_result.risk_factors:
                    st.error(f"⚠️ {risk}")

            with c2:
                st.subheader("Price Trend (Mock Data)")
                fig, ax = plt.subplots()
                ax.plot(prices["Date"], prices["Close"], color='blue')
                ax.set_title(f"{ticker} 30-Day Performance")
                ax.tick_params(axis='x', rotation=45)
                st.pyplot(fig)
                
                st.subheader("Relevant News")
                for n in news:
                    st.info(f"📰 **{n['source']}**: {n['title']} ({n['sentiment']})")

        except Exception as e:
            st.error(f"An error occurred during analysis: {e}")

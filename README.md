
# 📈 FinSight-Analyst

**Autonomous AI Investment Research Agent**

## 🚀 Overview
FinSight-Analyst is an intelligent financial research assistant that automates the due diligence process for investment analysis. By simulating a team of Wall Street analysts, it aggregates real-time market data, performs quantitative ratio analysis, and synthesizes news sentiment into professional investment memos.

### Business Value
-   **Speed**: Reduces preliminary research time from hours to seconds.
-   **Consistency**: Removes human bias from initial data aggregation and ratio analysis.
-   **Accessibility**: Democratizes high-level financial insights for retail investors.

## 🏗️ Architecture
The system employs a sequential Chain-of-Thought architecture:

1.  **Data Ingestion Layer**:
    -   Fetches price history (Mock/YFinance).
    -   Aggregates news headlines.
    -   Calculates key ratios (P/E, Debt/Equity).

2.  **Financial Analyst Agent**:
    -   *Role*: Senior Equity Research Analyst.
    -   *Task*: Analyzes data points to determine a "Bullish", "Bearish", or "Neutral" stance.
    -   *Output*: Structured Pydantic object with Key Drivers and Risks.

3.  **Reporting Agent**:
    -   *Role*: Financial Editor.
    -   *Task*: Converts raw analysis into a readable, formatted Markdown investment memo.

## 🛠️ Technical Stack
-   **LLM Orchestration**: LangChain
-   **Model**: OpenAI GPT-4o with Structured Output
-   **Data Processing**: Pandas
-   **Visualization**: Matplotlib
-   **Interface**: Streamlit Web App

## 📦 Installation & Setup

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/yourusername/FinSight-Analyst.git
    cd FinSight-Analyst
    ```

2.  **Create a Virtual Environment**
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure Environment**
    Create a `.env` file:
    ```env
    OPENAI_API_KEY=your_api_key_here
    ```

4.  **Run the Dashboard**
    ```bash
    streamlit run app.py
    ```

## 🖥️ Demo Scenario
1.  **User Input**: Ticker "TSLA"
2.  **System**:
    -   Fetches recent volatility data.
    -   Identifies news about "Regulatory Scrutiny" (Negative) vs "Record Deliveries" (Positive).
    -   Analyst Agent weighs these factors.
3.  **Output**:
    -   **Verdict**: "Neutral"
    -   **Target Price**: $245.00
    -   **Risk**: "Regulatory headwinds may impact short-term growth."
    -   **Chart**: Displays 30-day price trend with key support levels.

## 🔮 Future Enhancements
-   Integration with real Bloomberg Terminal API.
-   Support for Crypto and Forex markets.
-   Portfolio optimization using Modern Portfolio Theory (MPT).

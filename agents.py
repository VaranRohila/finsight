
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from pydantic import BaseModel, Field
from typing import List
from tools import FinancialDataTool

class AnalysisResult(BaseModel):
    ticker: str
    sentiment: str = Field(description="Bullish, Bearish, or Neutral")
    key_drivers: List[str] = Field(description="List of 3-5 main reasons for the sentiment")
    risk_factors: List[str] = Field(description="List of 2-3 potential risks")
    price_target: float = Field(description="projected price target")

class FinancialAnalystAgent:
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4o", temperature=0.5)
        self.tools = FinancialDataTool()
        
    def analyze_stock(self, ticker: str):
        # 1. Gather Data
        news = self.tools.get_company_news(ticker)
        ratios = self.tools.get_financial_ratios(ticker)
        prices = self.tools.get_stock_price_history(ticker)
        
        latest_price = prices.iloc[-1]["Close"]
        trend = "Upward" if prices.iloc[-1]["Close"] > prices.iloc[0]["Close"] else "Downward"

        # 2. Formulate Prompt
        # 2. Formulate Prompt
        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are a senior Wall Street Equity Research Analyst. 
            Analyze the provided financial data, news, and price trend.
            Produce a professional investment analysis.
            Be decisive: Bullish, Bearish, or Neutral.
            Focus on fundamentals (P/E, Debt) and sentiment (News)."""),
            ("human", """
            Ticker: {ticker}
            Current Price: {latest_price}
            Trend: {trend}
            
            Financial Ratios:
            {ratios}
            
            Recent News:
            {news}
            
            Generate a structured analysis.
            """)
        ])
        
        # 3. Chain Execution
        chain = prompt | self.llm.with_structured_output(AnalysisResult)
        result = chain.invoke({
            "ticker": ticker,
            "latest_price": f"${latest_price:.2f}",
            "trend": trend,
            "ratios": str(ratios),
            "news": str(news)
        })
        
        return result, prices, ratios, news

class ReportingAgent:
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4o", temperature=0.3)
    
    def generate_report(self, analysis: AnalysisResult, ticker: str):
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are a financial reporter. Convert the structured analysis into a professional Markdown investment memo."),
            ("human", """
            Ticker: {ticker}
            Sentiment: {sentiment}
            Target Price: {target_price}
            
            Key Drivers:
            {key_drivers}
            
            Risks:
            {risk_factors}
            
            Write a 3-paragraph executive summary. Use headers, bold text, and bullet points.
            """)
        ])
        
        chain = prompt | self.llm | StrOutputParser()
        return chain.invoke({
            "ticker": ticker,
            "sentiment": analysis.sentiment,
            "target_price": f"${analysis.price_target}",
            "key_drivers": str(analysis.key_drivers),
            "risk_factors": str(analysis.risk_factors)
        })

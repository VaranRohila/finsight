
import pandas as pd
import random
from datetime import datetime, timedelta

class FinancialDataTool:
    """
    Mock Financial Data Provider for Resume Demo purposes.
    Simulates a professional Bloomberg/Reuters terminal data feed.
    """
    
    def get_stock_price_history(self, ticker: str, days: int = 30) -> pd.DataFrame:
        """Generates realistic-looking mock price data for a given ticker."""
        # Seed for reproducibility based on ticker
        random.seed(sum(ord(c) for c in ticker))
        
        base_price = random.uniform(100, 1000)
        dates = [datetime.now() - timedelta(days=i) for i in range(days)]
        dates.reverse()
        
        prices = []
        current_price = base_price
        for _ in range(days):
            change = random.uniform(-0.05, 0.05)
            current_price *= (1 + change)
            prices.append(current_price)
            
        return pd.DataFrame({
            "Date": dates,
            "Close": prices
        })

    def get_company_news(self, ticker: str):
        """Returns mock news headlines with sentiment analysis."""
        # Static mock news for demo consistency
        mock_news = {
            "TSLA": [
                {"title": "Tesla Announces Record Deliveries for Q4", "sentiment": "Positive", "source": "FinanceDaily"},
                {"title": "Regulatory Scrutiny Increases on Autopilot", "sentiment": "Negative", "source": "TechCrunch"},
                {"title": "New Battery Tech Unveiled at Gigafactory", "sentiment": "Positive", "source": "EV World"}
            ],
            "AAPL": [
                {"title": "iPhone 16 Leaks Show Major Design Changes", "sentiment": "Neutral", "source": "MacRumors"},
                {"title": "Services Revenue Hits All-Time High", "sentiment": "Positive", "source": "Bloomberg"},
                {"title": "Supply Chain Issues Impact Asia Production", "sentiment": "Negative", "source": "Reuters"}
            ]
        }
        
        # Default generic news if ticker not found
        default_news = [
            {"title": f"{ticker} expands market share in key regions", "sentiment": "Positive", "source": "Global Markets"},
            {"title": f"Analyst upgrades {ticker} to 'Buy'", "sentiment": "Positive", "source": "Wall St Journal"},
            {"title": f"Market volatility affects {ticker} short-term outlook", "sentiment": "Neutral", "source": "MarketWatch"}
        ]
        
        return mock_news.get(ticker, default_news)

    def get_financial_ratios(self, ticker: str):
        """Returns mock financial ratios."""
        random.seed(sum(ord(c) for c in ticker))
        return {
            "P/E Ratio": round(random.uniform(15, 60), 2),
            "EPS": round(random.uniform(2, 10), 2),
            "Debt-to-Equity": round(random.uniform(0.1, 1.5), 2),
            "Profit Margin": f"{round(random.uniform(5, 25), 1)}%"
        }

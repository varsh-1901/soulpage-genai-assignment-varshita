def data_collector_agent():
    return {
        "company": "ABC Tech",
        "stock_price": "₹120",
        "news": "ABC Tech launched a new AI-based product."
    }

def analyst_agent(data):
    return f"""
Company: {data['company']}
Stock Price: {data['stock_price']}
News: {data['news']}

Insights:
- Positive market sentiment
- Moderate investment risk
"""

def orchestrator():
    data = data_collector_agent()
    report = analyst_agent(data)
    print(report)

if __name__ == "__main__":
    orchestrator()

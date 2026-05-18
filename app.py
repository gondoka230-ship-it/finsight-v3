from flask import Flask, render_template, jsonify, request
import json, random, math
from datetime import datetime, timedelta

app = Flask(__name__)

@app.template_filter("fmt")
def fmt_filter(value, fmt="{:,.0f}"):
    try:
        return fmt.format(value)
    except:
        return value

@app.template_filter("pct")
def pct_filter(value, total):
    try:
        return round(value / total * 100, 1)
    except:
        return 0

# Portfolio data
PORTFOLIO = [
    {"symbol": "AAPL", "name": "Apple Inc.", "shares": 150, "avg_cost": 142.50, "current": 189.84, "sector": "Technology"},
    {"symbol": "MSFT", "name": "Microsoft Corp.", "shares": 100, "avg_cost": 280.00, "current": 418.30, "sector": "Technology"},
    {"symbol": "NVDA", "name": "NVIDIA Corp.", "shares": 80, "avg_cost": 450.00, "current": 875.20, "sector": "Semiconductors"},
    {"symbol": "AMZN", "name": "Amazon.com Inc.", "shares": 60, "avg_cost": 125.00, "current": 185.60, "sector": "E-Commerce"},
    {"symbol": "GOOGL", "name": "Alphabet Inc.", "shares": 50, "avg_cost": 105.00, "current": 174.20, "sector": "Technology"},
    {"symbol": "TSLA", "name": "Tesla Inc.", "shares": 40, "avg_cost": 200.00, "current": 245.80, "sector": "Automotive"},
    {"symbol": "JPM", "name": "JPMorgan Chase", "shares": 70, "avg_cost": 135.00, "current": 198.40, "sector": "Finance"},
    {"symbol": "V", "name": "Visa Inc.", "shares": 45, "avg_cost": 220.00, "current": 278.90, "sector": "Finance"},
]

EXPENSES = [
    {"category": "Housing", "budget": 2500, "spent": 2500, "icon": "🏠"},
    {"category": "Food & Dining", "budget": 800, "spent": 642, "icon": "🍽️"},
    {"category": "Transportation", "budget": 400, "spent": 318, "icon": "🚗"},
    {"category": "Entertainment", "budget": 300, "spent": 275, "icon": "🎬"},
    {"category": "Shopping", "budget": 500, "spent": 420, "icon": "🛍️"},
    {"category": "Healthcare", "budget": 200, "spent": 85, "icon": "⚕️"},
    {"category": "Utilities", "budget": 350, "spent": 298, "icon": "💡"},
    {"category": "Investments", "budget": 3000, "spent": 3000, "icon": "📈"},
]

GOALS = [
    {"name": "Emergency Fund", "target": 50000, "current": 38500, "icon": "🛡️"},
    {"name": "House Down Payment", "target": 120000, "current": 72000, "icon": "🏠"},
    {"name": "Retirement (401k)", "target": 500000, "current": 185000, "icon": "🏖️"},
    {"name": "Vacation Fund", "target": 8000, "current": 5200, "icon": "✈️"},
]

AGENTS = [
    {"name": "Portfolio Optimizer", "model": "MiMo V2.5 Pro", "status": "active", "runs": 1240, "tokens": "8.4M", "desc": "Analyzes portfolio diversification and suggests rebalancing"},
    {"name": "Risk Assessor", "model": "MiMo V2.5", "status": "active", "runs": 890, "tokens": "5.1M", "desc": "Evaluates market risk exposure and volatility metrics"},
    {"name": "Tax Strategist", "model": "MiMo V2.5 Pro", "status": "idle", "runs": 560, "tokens": "3.8M", "desc": "Optimizes tax-loss harvesting and capital gains planning"},
    {"name": "Expense Analyst", "model": "MiMo V2.5", "status": "active", "runs": 2100, "tokens": "4.2M", "desc": "Tracks spending patterns and identifies savings opportunities"},
]

TRANSACTIONS = [
    {"date": "2026-05-20", "desc": "Grocery Store", "category": "Food & Dining", "amount": -87.42, "type": "debit"},
    {"date": "2026-05-20", "desc": "Salary Deposit", "category": "Income", "amount": 8500.00, "type": "credit"},
    {"date": "2026-05-19", "desc": "Electric Bill", "category": "Utilities", "amount": -142.30, "type": "debit"},
    {"date": "2026-05-19", "desc": "NVDA Dividend", "category": "Income", "amount": 320.00, "type": "credit"},
    {"date": "2026-05-18", "desc": "Restaurant", "category": "Food & Dining", "amount": -65.80, "type": "debit"},
    {"date": "2026-05-18", "desc": "Gas Station", "category": "Transportation", "amount": -48.50, "type": "debit"},
    {"date": "2026-05-17", "desc": "Amazon Purchase", "category": "Shopping", "amount": -129.99, "type": "debit"},
    {"date": "2026-05-17", "desc": "Freelance Payment", "category": "Income", "amount": 1200.00, "type": "credit"},
    {"date": "2026-05-16", "desc": "Netflix", "category": "Entertainment", "amount": -15.99, "type": "debit"},
    {"date": "2026-05-16", "desc": "401k Contribution", "category": "Investments", "amount": -1500.00, "type": "debit"},
]

def calc_portfolio():
    total_value = sum(h["shares"] * h["current"] for h in PORTFOLIO)
    total_cost = sum(h["shares"] * h["avg_cost"] for h in PORTFOLIO)
    total_gain = total_value - total_cost
    gain_pct = (total_gain / total_cost) * 100 if total_cost else 0
    return {
        "total_value": round(total_value, 2),
        "total_cost": round(total_cost, 2),
        "total_gain": round(total_gain, 2),
        "gain_pct": round(gain_pct, 2),
        "holdings": PORTFOLIO,
    }

@app.route("/")
def dashboard():
    portfolio = calc_portfolio()
    total_budget = sum(e["budget"] for e in EXPENSES)
    total_spent = sum(e["spent"] for e in EXPENSES)
    total_runs = sum(a["runs"] for a in AGENTS)
    return render_template("dashboard.html",
        total_runs=total_runs,
        portfolio=portfolio,
        expenses=EXPENSES,
        goals=GOALS,
        agents=AGENTS,
        transactions=TRANSACTIONS,
        total_budget=total_budget,
        total_spent=total_spent,
        net_worth=portfolio["total_value"] + 38500 + 72000 + 185000 + 5200,
    )

@app.route("/portfolio")
def portfolio_page():
    portfolio = calc_portfolio()
    sectors = {}
    for h in PORTFOLIO:
        val = h["shares"] * h["current"]
        sectors[h["sector"]] = sectors.get(h["sector"], 0) + val
    return render_template("portfolio.html", portfolio=portfolio, sectors=sectors)

@app.route("/expenses")
def expenses_page():
    return render_template("expenses.html", expenses=EXPENSES, transactions=TRANSACTIONS)

@app.route("/goals")
def goals_page():
    return render_template("goals.html", goals=GOALS)

@app.route("/agents")
def agents_page():
    return render_template("agents.html", agents=AGENTS)

@app.route("/api/portfolio")
def api_portfolio():
    return jsonify(calc_portfolio())

@app.route("/api/spending")
def api_spending():
    return jsonify({"expenses": EXPENSES, "transactions": TRANSACTIONS})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=6100, debug=False)

# 💰 FinSight — AI-Powered Personal Finance Intelligence

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.12](https://img.shields.io/badge/Python-3.12-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0-black.svg)](https://flask.palletsprojects.com)

> Multi-agent personal finance platform that tracks investments, analyzes spending patterns, and optimizes financial goals using MiMo V2.5 AI models.

## 🏗️ Architecture

```
┌─────────────┐    ┌──────────────┐    ┌─────────────┐
│  Portfolio   │───▶│  AI Agents   │───▶│  Insights   │
│  Tracker     │    │  (4 agents)  │    │  Dashboard  │
└─────────────┘    └──────────────┘    └─────────────┘
       │                   │                   │
       ▼                   ▼                   ▼
  ┌─────────┐      ┌─────────────┐     ┌──────────┐
  │ Markets │      │ MiMo V2.5   │     │ Reports  │
  │ Data    │      │ Pro + Base  │     │ & Alerts │
  └─────────┘      └─────────────┘     └──────────┘
```

## 🤖 AI Agents

| Agent | Model | Runs | Tokens/Day | Purpose |
|-------|-------|------|------------|---------|
| Portfolio Optimizer | MiMo V2.5 Pro | 1,240 | 8.4M | Diversification & rebalancing |
| Risk Assessor | MiMo V2.5 | 890 | 5.1M | Market risk & volatility |
| Tax Strategist | MiMo V2.5 Pro | 560 | 3.8M | Tax-loss harvesting |
| Expense Analyst | MiMo V2.5 | 2,100 | 4.2M | Spending patterns |

**Total: 4,790 runs/day · 21.5M tokens/day**

## 🚀 Quick Start

```bash
pip install flask
python app.py
# → http://localhost:6100
```

## 📊 Features

- **Portfolio Tracking**: Real-time P&L for 8 holdings across 4 sectors
- **Budget Management**: 8 expense categories with visual progress bars
- **Financial Goals**: Emergency fund, house payment, retirement, vacation
- **Transaction History**: Categorized income and expense tracking
- **AI Analysis**: 4 specialized agents for portfolio, risk, tax, and expense optimization

## 📄 License

MIT — see [LICENSE](LICENSE)

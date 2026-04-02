# 📡 Telecom AI Agent

An AI-powered customer churn analysis agent built with **Claude (Anthropic)** and **MCP (Model Context Protocol)**. The agent connects to an MCP server that exposes machine learning tools, uses Claude to reason over customer data, predict churn probability, and generate actionable retention recommendations for telecom support agents.

---

## ✨ Features

- 🤖 **Claude-powered reasoning** — uses Anthropic's Claude Sonnet to intelligently call ML tools and generate human-friendly analysis
- 🔌 **MCP tool integration** — Claude autonomously decides which tools to call and in what order
- 📊 **Churn prediction** — XGBoost model predicts churn probability with risk labels (low / medium / high)
- 🔍 **Explainability** — SHAP values identify the top factors driving each customer's churn risk
- 💬 **Conversational CLI** — interactive chat interface for support agents
- 🧠 **Conversation memory** — remembers context across multiple queries in a session

---

## 🏗️ Project Structure

```
telecom-ai-agent/
│
├── app/                          # MCP Server
│   ├── __init__.py
│   ├── server.py                 # FastMCP server (SSE on port 8000)
│   ├── tools/
│   │   ├── customer_tool.py      # Fetches customer data from CSV
│   │   ├── churn_tool.py         # Predicts churn probability (XGBoost)
│   │   └── explain_tool.py       # Explains churn factors (SHAP)
│   └── services/
│       └── shap_service.py       # SHAP value computation utility
│
├── client/                       # MCP Client + Claude Agent
│   ├── __init__.py
│   ├── claude_mcp_client.py      # Claude-powered MCP client (thread-safe)
│   ├── memory.py                 # Conversation memory (last 5 turns)
│   └── run_agent.py              # CLI entry point
│
├── notebooks/
│   └── train_model.py            # Train and save the XGBoost pipeline
│
├── data/
│   └── telco.csv                 # Telco customer churn dataset (Kaggle)
│
├── models/
│   └── churn_pipeline.pkl        # Trained model (generated after training)
│
├── .env                          # API keys — never commit this!
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ How It Works

```
User Query
    │
    ▼
Claude (claude_mcp_client.py)
    │  reasons about query, decides which tools to call
    ▼
MCP Server (app/server.py)
    ├── get_customer_data_tool   →  loads customer row from telco.csv
    ├── predict_churn_tool       →  runs XGBoost model → churn probability
    └── explain_churn_tool       →  runs SHAP → top risk factors
    │
    ▼
Claude generates final response
    │
    ▼
Support Agent sees analysis + recommendation
```

1. The **MCP Server** runs locally over SSE and exposes 3 ML tools
2. The **Claude MCP Client** connects, discovers tools, and enters an agentic loop — Claude calls tools, receives results, and reasons until it has a complete answer
3. The **CLI** provides an interactive chat session for support agents

---

## 🚀 Setup & Installation

### Prerequisites
- Python 3.10+
- `uv` package manager (recommended) or `pip`
- Anthropic API key — get one at https://console.anthropic.com

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/telecom-ai-agent.git
cd telecom-ai-agent
```

### 2. Create and activate a virtual environment
```bash
uv venv
source .venv/bin/activate        # Mac/Linux
.venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
uv add anthropic python-dotenv mcp shap pandas numpy scikit-learn joblib xgboost streamlit
```

Or with pip:
```bash
pip install -r requirements.txt
```

### 4. Create your `.env` file
```bash
echo "ANTHROPIC_API_KEY=your_key_here" > .env
```

### 5. Add the dataset
Place `telco.csv` in the `data/` folder.
Download from: https://www.kaggle.com/datasets/blastchar/telco-customer-churn

### 6. Train the model (one time only)
```bash
PYTHONPATH=. python notebooks/train_model.py
```
This saves `models/churn_pipeline.pkl`.

---

## ▶️ Running the Project

### Terminal 1 — Start the MCP Server
```bash
source .venv/bin/activate
python -m app.server
```
You should see:
```
INFO: Uvicorn running on http://127.0.0.1:8000
```

### Terminal 2 — Run the CLI Agent
```bash
source .venv/bin/activate
PYTHONPATH=. python client/run_agent.py
```
You should see:
```
✅ Connected! Tools: ['get_customer_data_tool', 'predict_churn_tool', 'explain_churn_tool']

Telecom AI Agent CLI
Type a question, or type 'exit' to quit.

>
```

---

## 💬 Example Queries

```
Analyze customer 7590-VHVEG
```
```
What is the churn risk for customer 0002-ORFBO?
```
```
Tell me about customer 0003-MKNFE and whether they might churn
```
```
Give me a retention recommendation for customer 7590-VHVEG
```

---

## 🔧 Tech Stack

| Component | Technology |
|-----------|------------|
| LLM | Claude Sonnet 4 (Anthropic) |
| Agent Protocol | MCP (Model Context Protocol) |
| ML Model | XGBoost + scikit-learn Pipeline |
| Explainability | SHAP (TreeExplainer) |
| Data | Telco Customer Churn (Kaggle) |
| Transport | SSE (Server-Sent Events) |
| Package Manager | uv |

---

## 📝 Notes

- The MCP server must be running **before** starting the client
- Customer IDs follow the format `NNNN-XXXXX` (e.g. `7590-VHVEG`)
- If no customer ID is found in the query, the agent defaults to `7590-VHVEG`
- Never commit your `.env` file or `models/*.pkl` to version control

---

## 🗺️ Roadmap

- [x] CLI interface with Claude + MCP
- [ ] Flask web UI (v2)
- [ ] Multi-customer batch analysis
- [ ] Customer ID autocomplete
- [ ] Export reports to PDF

---

## 📄 License

MIT License — feel free to use and build on this project.

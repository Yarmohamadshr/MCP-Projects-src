# 📡 Telecom AI Agent — Flask UI (v2)

An AI-powered customer churn analysis agent built with **Claude (Anthropic)**, **MCP (Model Context Protocol)**, and a **Flask web interface**. This is v2 of the project, replacing Streamlit with Flask for a more reliable async experience.

---

## 🏗️ Project Structure

```
telecom-ai-agent-flask/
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
├── client/
│   ├── claude_mcp_client.py      # Claude-powered MCP client (thread-safe)
│   └── memory.py                 # Conversation memory
│
├── templates/
│   └── index.html                # Flask chat UI
│
├── notebooks/
│   └── train_model.py            # Train and save the XGBoost pipeline
│
├── data/
│   └── telco.csv                 # Telco customer churn dataset
│
├── models/
│   └── churn_pipeline.pkl        # Trained model (generated after training)
│
├── flask_app.py                  # Flask entry point
├── .env                          # API keys — never commit!
├── .gitignore
└── requirements.txt
```

---

## 🚀 Setup & Installation

### 1. Create and activate virtual environment
```bash
uv venv
source .venv/bin/activate
```

### 2. Install dependencies
```bash
uv add anthropic python-dotenv mcp flask shap pandas numpy scikit-learn joblib xgboost
```

### 3. Create `.env` file
```
ANTHROPIC_API_KEY=your_key_here
```

### 4. Copy shared files from v1
Copy these from your v1 project into this project:
- `app/` folder (server + tools + services)
- `data/telco.csv`
- `models/churn_pipeline.pkl` (or retrain below)
- `notebooks/train_model.py`

### 5. Train the model (if needed)
```bash
PYTHONPATH=. python notebooks/train_model.py
```

---

## ▶️ Running the Project

### Terminal 1 — Start the MCP Server
```bash
source .venv/bin/activate
python -m app.server
```

### Terminal 2 — Start the Flask App
```bash
source .venv/bin/activate
PYTHONPATH=. python flask_app.py
```

Open http://localhost:5000 in your browser.

---

## 💬 Example Queries

```
Analyze customer 7590-VHVEG
What is the churn risk for customer 0002-ORFBO?
Tell me about customer 0003-MKNFE
Give me a retention recommendation for customer 7590-VHVEG
```

---

## 🔧 Tech Stack

| Component | Technology |
|-----------|------------|
| LLM | Claude Sonnet 4 (Anthropic) |
| Agent Protocol | MCP (Model Context Protocol) |
| Web Framework | Flask |
| ML Model | XGBoost + scikit-learn |
| Explainability | SHAP |
| Transport | SSE (Server-Sent Events) |

# 🚀 MCP Telecom Churn Intelligence Agent

## 📌 Overview

This project implements a **Model Context Protocol (MCP)-based AI system** for telecom customer analytics. It enables an LLM (e.g., Claude) to dynamically call tools for **customer data retrieval, churn prediction, explainability, and retention recommendations**.

The system simulates a **Decision Scientist Agent**, capable of analyzing customer profiles and generating actionable business insights.

---

## 🧠 Architecture

### 🔹 High-Level Flow

User Query → LLM (MCP Client) → MCP Server → Tools → Results → LLM Response

### 🔹 Components

* **MCP Client (Claude / Inspector)**
  Interprets user queries and orchestrates tool calls

* **MCP Server (Python)**
  Registers tools and executes them

* **Tools Layer**

  * `get_customer_data` → Fetch customer features
  * `predict_churn` → ML-based churn prediction
  * `explain_churn` → Business explanation of churn drivers
  * `recommend_action` → Retention strategy

* **Data Layer**

  * Telco Customer Churn Dataset (public dataset)

* **ML Model**

  * Scikit-learn pipeline (Logistic Regression + preprocessing)

---

## 🧩 Project Structure

```
mcp-telecom-churn-agent/
│
├── app/
│   ├── server.py
│   ├── tools/
│   ├── services/
│
├── data/
├── models/
├── notebooks/
├── tests/
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone repo

```bash
git clone <your-repo-link>
cd mcp-telecom-churn-agent
```

### 2. Create environment

```bash
python -m venv myenv
source myenv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add dataset

Place the Telco dataset in:

```
data/WA_Fn-UseC_-Telco-Customer-Churn.csv
```

---

## 🧪 Run the Project

### Train model

```bash
python notebooks/train_model.py
```

### Test pipeline locally

```bash
python -m tests.test_local_flow
```

### Run MCP server

```bash
python -m app.server
```

---

## 🔍 Example Workflow

User Query:

> Analyze customer 7590-VHVEG and recommend retention action.

Tool Execution:

1. get_customer_data
2. predict_churn
3. explain_churn
4. recommend_action

Output:

* Churn probability
* Key risk factors
* Recommended retention strategy

---

## 💡 Key Features

* MCP-based tool orchestration
* ML-powered churn prediction
* Explainable AI (business-driven explanations)
* Decision-focused recommendations
* Modular tool design

---

## 🧑‍💻 Author

**Sahar Yarmohammadtoosky**
Ph.D. Data Science | AI/ML | Multi-Agent Systems

---

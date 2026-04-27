# 🚀 Semantic Intent Router for Multi-LLM Dispatch

## 📌 Overview

This project implements a **semantic routing system** that intelligently directs user queries to the most suitable LLM.

Instead of using a single model, it:

* Classifies user intent using embeddings
* Routes queries to specialized models (coding, writing, math)
* Applies confidence thresholds
* Falls back to clarification when needed
* Logs routing decisions in SQLite

👉 Enables efficient and scalable multi-LLM systems.

---

## 🧠 How It Works

1. **User Query**

   * Example: “Write Python code for sorting”

2. **Embedding**

   * Convert query into vector representation

3. **Semantic Matching**

   * Compare with predefined intent examples

4. **Routing Decision**

   * Select best route based on cosine similarity

5. **Dispatch**

   * Send query to appropriate LLM

6. **Logging**

   * Store decision in SQLite

---

## 📂 Project Structure

```bash id="t9m3k1"
semantic-router-llm/
│── main.py        # Dispatcher
│── router.py      # Routing logic
│── llm.py         # LLM wrappers
│── embed.py       # Embedding function
│── db.py          # SQLite logging
│── requirements.txt
│── README.md
```

---

## ⚙️ Installation

```bash id="c5n8x2"
pip install -r requirements.txt
```

---

## ▶️ Run Project

```bash id="v4r7p1"
python main.py
```

---

## 🧪 Example Queries

```bash id="k1m7z3"
"Write a Python function"
"Summarize this article"
"Solve this equation"
```

---

## 🧾 Example Output

```bash id="f9k2w8"
Route: coding (score=0.89)
<Generated Python code output>
```

---

## 🧠 Real Use Case

If you're building:

* AI assistants
* Multi-agent systems
* Chatbots with specialized skills

👉 This system helps:

* Route tasks to best model
* Improve response quality
* Reduce cost by using right model

---

## 🛠️ Tech Stack

* Python
* OpenAI API
* NumPy
* SQLite

---

## 🔥 Future Improvements

* 🔀 Dynamic routing using ML models
* 📊 Dashboard for route analytics
* 🔁 Retry with alternate routes
* 🌐 FastAPI API layer
* 🧠 Context-aware routing

---

## 💡 Key Idea

> Right query → Right model → Better output

---

## 📜 License

MIT License

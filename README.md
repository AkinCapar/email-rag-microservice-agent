# 🤖 Autonomous Email RAG Agent & Triage Microservice

An intelligent email triage and automation microservice designed to process customer support inquiries autonomously. Built with **FastAPI**, **LangGraph**, **Pinecone (RAG)**, and the **Gmail API**, this system eliminates repetitive support workflows by combining company knowledge bases with state-driven LLM reasoning.

---

## 🎯 Project Overview & Knowledge Base (Akin Streetwear)

Customer support teams spend countless hours answering repetitive queries. To simulate a production-grade e-commerce backend, this project incorporates a fictional apparel brand (**"Akin Streetwear"**) complete with a comprehensive knowledge base.

The AI agent accurately retrieves and applies policies from this dataset:
* **Refund Policy:** 30-day window, online return portal rules, store credit, and restocking fees.
* **Shipping & VIP Tiers:** Delivery timelines, regional zones, and member-specific perks (waived fees for top tiers).
* **FAQs & Sizing:** Product fit guidelines (e.g., 'Aura Core' t-shirt sizing) and tracking protocols.

---

## 🧠 Core Engineering Features

What sets this project apart from basic script-based AI tools are several core engineering decisions focusing on reliability, observability, and deployment:

### 1. State-Driven Agentic Architecture (LangGraph)
Instead of using linear, hallucination-prone prompt chains, this system utilizes **LangGraph** to build a deterministic state machine. 
* **State Management:** The agent maintains context across the entire workflow.
* **Routing & Loops:** It evaluates retrieved RAG data and intelligently decides whether it has enough information to draft a response, or if it needs to cycle back for more context, preventing infinite loops.

### 2. Dual-Layer Testing & Evaluation (Ragas & Pytest)
To guarantee enterprise-grade reliability, the system implements a two-pronged testing strategy:
* **LLM-as-a-Judge Evaluation (Ragas):** An offline evaluation pipeline using a predefined "Golden Dataset". It measures **Faithfulness** (catching AI hallucinations, like inventing a 30-day return policy when the doc says 14 days) and **Answer Relevancy**.
* **Unit & Mock Testing (Pytest):** Asynchronous endpoint tests that mock external dependencies (Gmail API, LangGraph). This ensures the core routing and API logic work flawlessly without making real API calls or incurring token costs.

### 3. LLM Observability & Tracing (LangSmith)
To ensure the agent behaves predictably in a production environment, the project is fully integrated with **LangSmith**.
* **Traceability:** Every state transition, retrieved document from Pinecone, and LLM prompt/response is logged.
* **Debugging:** Allows deep inspection of agent trajectories, token usage, and latency, making the black-box LLM workflow fully transparent.

### 4. Dockerized Production Deployment
This service is not just a local script; it is packaged for real-world server deployment.
* **Containerization:** Fully containerized using **Docker**, ensuring that the microservice can be spun up on any remote server instantly.
* **Shadow Mode Execution:** Generates responses strictly as Gmail drafts (Human-in-the-loop) rather than auto-sending, effectively functioning as a safe "Shadow Test" in production.

---

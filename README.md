# HR Copilot (Simulation Platform)

🚀 **Project Status: Beta Architecture Showcase**

https://hr-copilot-bot.onrender.com/


An intelligent, context-aware HR Leave Workflow Orchestrator built using a decoupled client-server architecture. This platform uses structural Natural Language Understanding (NLU) logic pipelines to parse conversational intentions into formal, ACID-compliant relational transactional states.

---

## 🔒 Proprietary Ownership Notice & Terms of Use

**Copyright (c) 2026 Manish Kumar. All rights reserved.**

This repository, its integrated backend orchestration algorithms, structural architectures, and frontend layout modules are the sole proprietary property of the author (**Manish Kumar**). 

* **No Redistribution or Adaptation:** You are explicitly forbidden from cloning, duplicating, modifying, or redistributing this application codebase or any of its constituent sub-modules for public or commercial deployments without direct, express written permission from the copyright owner.
* **Portfolio Evaluation Exemption:** Recruiters, hiring engineering managers, and clients are granted full permission to view, review, and evaluate the structural systems layout strategies for the sole purpose of technical capacity assessments.

---

## 🛠️ Architecture Overview

The system features complete separation of concerns between transactional business components and browser interfaces:

* **Central Backend Server (`/backend`):** A Flask-powered REST API engine hosting transaction-safe endpoints that interfaces dynamically with processing pipelines without tight coupling.
* **Core NLU Processing Engine (`/gptbot`):** A dual-stage intent processor that parses natural text strings into valid, contract-validated JSON instructions, matches hierarchal rules across branches, and updates transactional states natively.
* **Decoupled Frontend Engine (`/frontend`):** A modern, high-performance web UI built using native semantic HTML elements, custom responsive styling assets, and an independent JavaScript client service (`api.js`) powered by the Fetch API.

---

## 🚀 Local Installation & Execution Checklist

### 1. Configure the Environment Layout Boundary
Create a `.env` configuration mapping template file at the root of your repository:
```ini
GROQ_API_KEY=your_inference_api_key_here
SMTP_SENDER_EMAIL=your_configured_dispatch_account@gmail.com
SMTP_SENDER_PASSWORD=your_secure_google_app_password
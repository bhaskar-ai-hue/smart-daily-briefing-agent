# 📅 AI Smart Daily Briefing & Life Planner Agent
## Solves Daily Inbox Overload, Disjointed Schedules & Weather-Context Planning

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Zero Dependency](https://img.shields.io/badge/Zero--Dependency-HTTP_Server-brightgreen?style=for-the-badge&logo=python&logoColor=white)](https://github.com/bhaskar-ai-hue/smart-daily-briefing-agent)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

**DailyBrief.AI** (`smart-daily-briefing-agent`) is a lightweight, high-utility autonomous AI assistant designed to solve a major daily productivity problem: **disconnected data silos**. Professionals waste massive hours manually checking email inboxes, correlating message requests with their calendar schedules, checking the weather, planning attire, and planning commute adjustments. 

This agent integrates **Email Summarization**, **Weather Contextualization**, and **Dynamic Calendar Time-Blocking** into a single, cohesive, zero-dependency execution pipeline.

---

## 📐 Data Flow & System Architecture

The agent runs a highly orchestrated ETL and planning pipeline to compile the daily brief:

```mermaid
graph TD
    A["📩 Raw Inboxes (Sarah, David, HR)"] --> D["⚙️ Parser & Normalization Engine"]
    B["🌧️ Daily Weather Forecast API"] --> D
    C["📅 Calendar Meetings Database"] --> D
    D --> E["🧠 LLM Context-Aware Router (Gemini/OpenAI)"]
    E --> F["📅 Dynamic Time-Block Optimizer"]
    E --> G["💬 Draft Auto-Reply Generator"]
    F --> H["🎨 Premium Glassmorphic Web Portal (Port 8002)"]
    G --> H
```

---

## 🛠️ Key Technological Features

*   **Executive Email Summarizer**: Performs multi-intent extraction on unread communications, categorizing messages into priority levels (High/Medium/Low) and compiling immediate action lists.
*   **One-Click Responder**: Auto-generates standard business responses based on extracted action items, transmitting completed replies in one click.
*   **Weather-Context Schedule Optimizer**: Analyzes daily weather parameters to suggest appropriate attire and recommend travel adjustments (e.g. monsoonal rain flash-flood delay advice).
*   **Dynamic Time-Block Scheduler**: Dynamically inserts focus blocks for urgent email tasks in between pre-existing calendar meetings.
*   **Zero-Dependency Design**: Built entirely in Python using native standard libraries (`http.server`, `urllib`), operating seamlessly without bloated virtual environments or third-party packages.

---

## 🚀 Quick Start & Execution

To run this agent on your local machine:

### 1. Execute the Local Web Server
Start the unbuffered Python backend script:
```bash
python main.py
```

### 2. Access the Cyber-Theme Dashboard
Open your browser and navigate to:  
**`http://localhost:8002`**

### 3. Verify Operational Tasks
*   Review the **Dynamic Time-Blocked Timeline** displaying automatically populated email tasks.
*   Check the **Weather Prep Advisory** recommending clothing and schedule changes.
*   Click **"Send Draft Reply"** on any email to simulate immediate automated response transmission.

---

## 📁 Repository Structure

```text
smart-daily-briefing-agent/
├── main.py              # Pure Python server & agent planning engine (Port 8002)
├── README.md            # Recruiter-facing system documentation
└── static/              # Visual user dashboard assets
    ├── index.html       # Semantically structured HTML5 panel layout
    ├── style.css        # Premium glassmorphic stylesheets & grids
    └── app.js           # Client-side dynamic fetches & toast controls
```

---

## 🧬 Systems Philosophy

This project showcases a key engineering commitment: **building robust, production-grade tools without heavy dependencies**. By relying on standard Python runtimes and clean HTML5 elements, the system loads in milliseconds, remains immune to third-party supply chain vulnerabilities, and runs silently and reliably in any host environment.

---

## 📄 License

This repository is released fully under the permissive **MIT License**.

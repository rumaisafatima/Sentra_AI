# SENTRA AI — Supply Chain Risk Intelligence Platform

> AI-powered supply chain risk monitoring, disruption prediction, and autonomous mitigation for procurement teams.

---

## Live Demo

🚀 **[View Live on Render →](https://sentra-ai.onrender.com)**

---

## Features

| Feature | Description |
|---|---|
| 🌍 **Global Risk Heat Map** | SVG world map with 13 country supplier dots, color-coded by risk level |
| 🤖 **Agent Console** | Sentinel Agent scans any supplier and returns risk score, drivers, confidence |
| 📋 **Disruption Playbook** | Auto-generated crisis response with alternative suppliers, cost comparison, ROI |
| 💬 **Procurement Chat** | Natural language queries — works without a backend |
| 📊 **Risk Timeline / Gantt** | Horizontal risk window chart with automatic conflict detection |
| ⚡ **What-If Simulator** | Toggle disruption scenarios, see financial exposure recalculate live |
| 🔔 **Alert Notification Drawer** | Bell icon → slide-in panel with categorised alerts |
| 🔍 **Global Search** | Live dropdown searching 24 indexed items (suppliers, risks, SKUs, pages) |
| 🔐 **Auth System** | Login, register, password strength meter, session management |

---

## Pages

```
login.html        — Authentication
register.html     — Account creation
index.html        — Command Center (main dashboard)
suppliers.html    — Supplier Intelligence Hub (13 suppliers)
agent.html        — Agent Console (Sentinel Agent risk scanner)
playbook.html     — Disruption Playbook (crisis response)
chat.html         — Procurement Chat (natural language AI)
timeline.html     — Risk Timeline (Gantt view)
```

---

## Tech Stack

- **Frontend**: Pure HTML + [Alpine.js](https://alpinejs.dev/) + [Tailwind CSS](https://tailwindcss.com/) (CDN)
- **Charts**: [Chart.js](https://www.chartjs.org/)
- **Icons**: [Lucide](https://lucide.dev/)
- **Auth**: localStorage / sessionStorage (client-side demo auth)
- **Backend** *(optional)*: Python FastAPI — required only for real AI responses

---

## Running Locally

### Option 1 — Open directly (no server needed)
```bash
open index.html   # macOS
# or just double-click index.html in Finder
```
> All features including AI analysis work via intelligent local fallbacks.

### Option 2 — Local HTTP server (recommended)
```bash
cd sentra-ai
python3 -m http.server 3000
# then open http://localhost:3000/login.html
```

### Option 3 — With AI backend
```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
# Add your API key to .env:
# ANTHROPIC_API_KEY=sk-ant-...  (recommended)
# OPENAI_API_KEY=sk-...
# GROK_API_KEY=xai-...
uvicorn main:app --reload --port 8000
```

---

## Demo Credentials

| Email | Password | Role |
|---|---|---|
| admin@sentra.ai | Sentra@2024 | Administrator |
| demo@sentra.ai | Demo@1234 | Analyst |
| rumaisa@sentra.ai | MyPassword123 | Procurement Manager |
| analyst@sentra.ai | Analyst@2024 | Supply Chain Analyst |

---

## Suppliers Monitored

13 suppliers across 13 countries:

🇸🇬 Singapore · 🇯🇵 Japan · 🇵🇰 Pakistan · 🇧🇩 Bangladesh · 🇨🇳 China · 🇮🇳 India · 🇹🇷 Türkiye · 🇲🇽 Mexico · 🇩🇪 Germany · 🇦🇪 UAE · 🇺🇸 USA · 🇲🇨 Monaco · 🇨🇭 Switzerland

---

## Deployment on Render

See [DEPLOY.md](DEPLOY.md) for full Render deployment instructions.

---

## Project Structure

```
sentra-ai/
├── index.html          # Command Center
├── suppliers.html      # Supplier Hub
├── agent.html          # Agent Console
├── playbook.html       # Disruption Playbook
├── chat.html           # Procurement Chat
├── timeline.html       # Risk Timeline
├── login.html          # Login
├── register.html       # Register
├── auth.js             # Auth guard
├── data/
│   ├── suppliers.json  # 13 supplier records
│   ├── agents.json     # Agent feed data
│   └── risks.json      # Risk events
└── backend/
    ├── main.py         # FastAPI app
    ├── requirements.txt
    └── .env.example
```

# SENTRA AI — Render Deployment Guide

This app has two parts that can be deployed independently:
1. **Frontend** (HTML/JS/CSS) — deploy as a Static Site
2. **Backend** (Python FastAPI) — deploy as a Web Service *(optional — app works without it)*

---

## Part 1: Deploy Frontend as Static Site on Render

### Step 1 — Create a Static Site on Render

1. Go to [render.com](https://render.com) → Sign in
2. Click **New +** → **Static Site**
3. Connect your GitHub account and select the `Sentra_AI` repository
4. Configure:

| Setting | Value |
|---|---|
| **Name** | `sentra-ai` |
| **Branch** | `main` |
| **Root Directory** | *(leave blank — root of repo)* |
| **Build Command** | *(leave blank — no build needed)* |
| **Publish Directory** | `.` |

5. Click **Create Static Site**
6. Render will deploy in ~30 seconds
7. Your app is live at: `https://sentra-ai.onrender.com`

### The default page issue
Render serves `index.html` by default. But our app starts at `login.html`.

**Fix**: Add a Render redirect rule:
- In your Static Site settings → **Redirects/Rewrites**
- Add rule: `Source: /` → `Destination: /login.html` → Type: **Redirect (301)**

---

## Part 2: Deploy Backend on Render (Optional)

The backend enables real AI responses in the Agent Console and Supplier Hub. Without it, the app uses intelligent local fallbacks.

### Step 1 — Create a Web Service

1. Click **New +** → **Web Service**
2. Select the same `Sentra_AI` repository
3. Configure:

| Setting | Value |
|---|---|
| **Name** | `sentra-ai-backend` |
| **Branch** | `main` |
| **Root Directory** | `backend` |
| **Runtime** | `Python 3` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `uvicorn main:app --host 0.0.0.0 --port $PORT` |
| **Instance Type** | Free |

### Step 2 — Add Environment Variables

In the Web Service → **Environment** tab, add ONE of:

| Key | Value |
|---|---|
| `ANTHROPIC_API_KEY` | `sk-ant-...` (recommended) |
| OR `OPENAI_API_KEY` | `sk-...` |
| OR `GROK_API_KEY` | `xai-...` |

### Step 3 — Update Frontend to use backend URL

Once the backend is deployed (e.g. `https://sentra-ai-backend.onrender.com`), update these files:

In `agent.html` — find:
```js
fetch('http://localhost:8000/api/agent-scan', ...
```
Replace with:
```js
fetch('https://sentra-ai-backend.onrender.com/api/agent-scan', ...
```

In `suppliers.html` — find:
```js
fetch('http://localhost:8000/api/supplier-summary', ...
```
Replace with:
```js
fetch('https://sentra-ai-backend.onrender.com/api/supplier-summary', ...
```

Then commit and push — Render auto-deploys on push.

---

## Part 3: Push to GitHub & Auto-Deploy

Every `git push` to `main` triggers an automatic re-deploy on Render.

```bash
git add .
git commit -m "Update"
git push origin main
# Render auto-deploys in ~30 seconds
```

---

## Environment Summary

| Component | URL | Notes |
|---|---|---|
| Frontend (Static Site) | `https://sentra-ai.onrender.com` | Always free |
| Backend (Web Service) | `https://sentra-ai-backend.onrender.com` | Free tier sleeps after 15min |
| GitHub Repo | `https://github.com/rumaisafatima/Sentra_AI` | Source |

---

## Important Notes

- **Free tier backend sleeps** after 15 minutes of inactivity — first request takes ~30s to wake up. This is fine for demos.
- The app is **fully functional without the backend** — all features work via local fallbacks.
- `auth.js` uses `localStorage` — authentication state persists between page refreshes but is browser-local (not a real server-side auth system).
- The `.env` file is in `.gitignore` and will NOT be pushed to GitHub. Add your API key via Render's Environment Variables dashboard.

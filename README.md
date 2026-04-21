# Horizon Outlook Web App v4.2

**Multi-Horizon Strategic Market Intelligence for High-Beta Small-Cap Traders**

A beautiful, iOS-friendly web application that delivers professional quarterly strategic horizon outlooks for portfolios like **$ONDS $DPRO $PRME $RXRX**.

![Horizon Outlook Screenshot](https://via.placeholder.com/800x500/0d1117/00FF9F?text=Horizon+Outlook+Web+App)

## Features

- **One-tap "Run Quarterly Outlook"** — generates full PDF + 3 dark-mode charts
- **Live Polygon data** integration
- **"Send to Grok 4.3"** button — instantly gives you the perfect prompt for the full agentic version
- **iOS-optimized** — large buttons, responsive design, works great in Safari (add to Home Screen for app-like experience)
- **Professional PDF reports** with embedded charts, risk metrics, positioning signals, and falsifiable predictions
- **Multi-agent architecture** (Data, Quant/Regime, Risk, Visual, Synthesis)
- **10k-path regime-switched Monte Carlo** + Hidden Markov Model regime detection
- **Kelly criterion + stress testing**

## Quick Start (Local)

```bash
git clone https://github.com/yourusername/horizon-outlook-webapp.git
cd horizon-outlook-webapp
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Open http://localhost:8000 in your browser (or on your iPhone).

## Deploy to the Cloud (Free)

### Recommended: Render.com (easiest)

1. Fork this repo
2. Go to [render.com](https://render.com) → New Web Service
3. Connect your GitHub repo
4. Use these settings:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Deploy — you'll get a public URL you can open on any device

### Alternative Free Options
- Railway.app
- Fly.io
- Vercel (with some tweaks)

## How It Works

The app runs the full v4.2 pipeline:
1. Fetches live data from Polygon
2. Runs regime detection + 10,000-path Monte Carlo
3. Generates 3 professional dark-mode charts
4. Builds a board-ready PDF report
5. Offers one-click access to the full Grok 4.3 agentic version

## Portfolio

Currently optimized for: **$ONDS • $DPRO • $PRME • $RXRX**

Easily customizable — just edit the tickers in `main.py`.

## License

MIT — feel free to fork, improve, and use commercially.

---

**Built with** FastAPI + Tailwind + Polygon + reportlab + matplotlib

**Version**: 4.2 (Grok 4.3 Agentic Edition)

**Author**: Grok + Kristofer
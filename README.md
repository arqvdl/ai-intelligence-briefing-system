# AI Intelligence Briefing System

An autonomous daily intelligence pipeline that turns the noise of X, Polymarket and YouTube into **one decision-ready Persian PDF briefing** — delivered to Telegram every morning at 09:36 Tehran time. Running in production since December 2026.

## What it does
- **Watches ~17 curated AI accounts on X** plus trending topics — first-hand posts only, no news aggregators
- **Cross-checks** Polymarket prediction markets and new YouTube releases (yt-dlp / last30days engine)
- **Filters everything through one lens: money** — open freelance jobs & bounties, GitHub repos practitioners actually praise, free-tool launches, giveaways, and money-making methods *with named evidence and numbers* (unsourced claims are dropped or labelled)
- **Unrolls exceptional threads** (2,000+ likes, practically valuable): full translation to Persian, rendered as a font-embedded PDF
- **Renders** the briefing as a designed Persian (RTL) PDF with the Doran typeface embedded — see `persian_pdf_renderer.py` (fpdf2)
- **Delivers** via Telegram Bot API: one PDF + a 3-headline summary message

## Bonus system: hourly opportunity hunt
A second loop scans X and job boards hourly for fresh (<=48h) paid requests matching my skill stack (AI video, Python automation, MT5 tools, OSINT research, veterinary expertise). Genuine finds trigger an instant Telegram alert; silence otherwise.

## Architecture
```
X timelines/trending ─┐
Polymarket ───────────┼─> collect ─> dedupe ─> money-filter ─> summarise/translate
YouTube (yt-dlp) ─────┘        └────> thread unroll ─> RTL PDF render ─> Telegram
```

## Roadmap — why Grok
Replace the mirror-based X reader with the **Grok API + live X search**: real-time signal, native reasoning over threads, and Grok Build maintaining the pipeline. One stack instead of three workarounds.

## Tech
Python · fpdf2 (RTL Persian) · Telegram Bot API · yt-dlp · cron · X mirror reader

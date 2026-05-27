---
title: python-telegram-bot
radar_quadrant: Languages & Frameworks
radar_ring: Assess
radar_position: inner
created: 2026-05-22
last_updated: 2026-05-22
related: ["[[TelegramBotOnCloudRun]]"]
---

# python-telegram-bot

python-telegram-bot is the de facto standard Python library for building Telegram bots. It provides a pure async interface covering the full Telegram Bot API (9.6 as of 2024) with high-level abstractions for common bot patterns.

## Architecture

The library has two layers:

- **`telegram`** — low-level API wrapper with native types for every Telegram object and method
- **`telegram.ext`** — high-level application framework: `Application` (lifecycle management), `CommandHandler`, `MessageHandler`, `ConversationHandler` (multi-step dialogue state machines), and `JobQueue` (scheduled tasks via APScheduler)

The library is fully asynchronous (Python 3.10+, `asyncio`-based), making it suitable for webhook deployments on serverless platforms such as Cloud Run.

## Key Capabilities

- Full Bot API 9.6 coverage — all types and methods natively supported
- Conversation handlers manage multi-step interactions with per-user state
- JobQueue enables cron-style scheduled messages without a separate scheduler
- Inline keyboard and callback query handling built-in
- Webhook and polling modes both supported

## Radar Assessment

python-telegram-bot sits at Languages & Frameworks → Assess inner. The library is the standard choice for Python Telegram bot development (29,156 stars, LGPLv3, actively maintained, updated daily). Inner position reflects minimal adoption friction (`pip install python-telegram-bot`), full API coverage, and direct applicability to the Telegram Bot on Cloud Run blip already on the radar. The remaining gate before Trial is a completed bot deployment handling real user interactions.

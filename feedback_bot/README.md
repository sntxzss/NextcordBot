# Feedback Bot

Discord-бот на nextcord: /feedback відкриває форму (тема, оцінка 1–5, відгук), а бот надсилає embed у канал відгуків.

Створи канал #feedback і впиши його ID у `.env` як `FEEDBACK_CHANNEL_ID`. Боту потрібні права View Channel, Send Messages і Embed Links у цьому каналі.

## Запуск

```
py -m venv venv
venv\Scripts\pip install -r requirements.txt
copy .env.example .env   # заповни DISCORD_TOKEN, GUILD_ID і FEEDBACK_CHANNEL_ID
venv\Scripts\python bot.py
```

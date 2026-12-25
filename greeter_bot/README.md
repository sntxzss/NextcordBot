# Greeter Bot

Простий Discord-бот на nextcord: вітає нових учасників у системному каналі, ставить 👋 на привітання в чаті й рахує їх (/greetings).

У Developer Portal → Bot увімкни **Server Members Intent** і **Message Content Intent**.

## Запуск

```
py -m venv venv
venv\Scripts\pip install -r requirements.txt
copy .env.example .env   # заповни DISCORD_TOKEN і GUILD_ID
venv\Scripts\python bot.py
```

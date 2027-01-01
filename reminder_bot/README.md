# Reminder Bot

Discord-бот на nextcord: /remind зберігає нагадування в `reminders.json`, а фонова задача раз на 30 секунд надсилає ті, чий час настав. /reminders показує твої нагадування.

## Запуск

```
py -m venv venv
venv\Scripts\pip install -r requirements.txt
copy .env.example .env   # заповни DISCORD_TOKEN і GUILD_ID
venv\Scripts\python bot.py
```

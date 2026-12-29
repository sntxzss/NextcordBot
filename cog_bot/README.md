# Cog Bot

Discord-бот на nextcord, розкладений по Cog-ах:

- `main.py` — налаштування й запуск
- `cogs/dice.py` — /roll, /choose
- `cogs/profile.py` — /profile, /serverinfo
- `cogs/errors.py` — обробник помилок, /boom
- `utils.py` — спільні функції

У Developer Portal → Bot увімкни **Server Members Intent**.

## Запуск

```
py -m venv venv
venv\Scripts\pip install -r requirements.txt
copy .env.example .env   # заповни DISCORD_TOKEN і GUILD_ID
venv\Scripts\python main.py
```

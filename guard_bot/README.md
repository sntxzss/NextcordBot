# Guard Bot

Dice Bot з глобальним обробником помилок, модераторською /clear і /daily з cooldown 60 секунд.

Для /clear боту потрібні права **Manage Messages** і **Read Message History**.

## Запуск

```
py -m venv venv
venv\Scripts\pip install -r requirements.txt
copy .env.example .env   # заповни DISCORD_TOKEN і GUILD_ID
venv\Scripts\python bot.py
```

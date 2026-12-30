# Poll Bot

Discord-бот на nextcord: /poll створює голосування з кнопками «Так» і «Ні». Одна людина — один голос; через 60 секунд без натискань голосування завершується.

## Запуск

```
py -m venv venv
venv\Scripts\pip install -r requirements.txt
copy .env.example .env   # заповни DISCORD_TOKEN і GUILD_ID
venv\Scripts\python bot.py
```

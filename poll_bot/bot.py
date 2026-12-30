import os

import nextcord
from dotenv import load_dotenv
from nextcord.ext import commands

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID"))

bot = commands.Bot()


@bot.event
async def on_ready():
    print(f"Бот {bot.user} онлайн!")


bot.run(TOKEN)

import os

import nextcord
from dotenv import load_dotenv
from nextcord.ext import commands

load_dotenv()

intents = nextcord.Intents.default()
intents.members = True
bot = commands.Bot(intents=intents, default_guild_ids=[int(os.getenv("GUILD_ID"))])


@bot.event
async def on_ready():
    print(f"Бот {bot.user} онлайн!")


bot.load_extension("cogs.dice")
bot.load_extension("cogs.profile")
bot.load_extension("cogs.errors")

bot.run(os.getenv("DISCORD_TOKEN"))

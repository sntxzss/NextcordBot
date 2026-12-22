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


@bot.slash_command(description="Перевірити затримку бота", guild_ids=[GUILD_ID])
async def ping(interaction: nextcord.Interaction):
    await interaction.response.send_message(f"Pong! {round(bot.latency * 1000)} мс")


@bot.slash_command(description="Інформація про бота", guild_ids=[GUILD_ID])
async def about(interaction: nextcord.Interaction):
    await interaction.response.send_message(
        "👋 Hello Bot — мій перший Discord-бот на nextcord.\n"
        "Автор: sntxzss\n"
        "Вміє: /ping — показує затримку, /about — розповідає про себе."
    )


bot.run(TOKEN)

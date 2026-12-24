import os

import nextcord
from dotenv import load_dotenv
from nextcord.ext import commands

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID"))

CITIES = {
    "Київ": (50.45, 30.52),
    "Львів": (49.84, 24.03),
    "Одеса": (46.48, 30.73),
    "Харків": (49.99, 36.23),
    "Дніпро": (48.46, 35.05),
}

bot = commands.Bot()


@bot.event
async def on_ready():
    print(f"Бот {bot.user} онлайн!")


@bot.slash_command(description="Перевірити затримку бота", guild_ids=[GUILD_ID])
async def ping(interaction: nextcord.Interaction):
    await interaction.response.send_message(f"Pong! {round(bot.latency * 1000)} мс")


@bot.slash_command(description="Поточна погода в місті", guild_ids=[GUILD_ID])
async def weather(
    interaction: nextcord.Interaction,
    city: str = nextcord.SlashOption(description="Місто", choices=list(CITIES)),
):
    await interaction.response.send_message(city)


bot.run(TOKEN)

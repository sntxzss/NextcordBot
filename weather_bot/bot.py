import os

import httpx
import nextcord
from dotenv import load_dotenv
from nextcord.ext import commands

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID"))

API_URL = "https://api.open-meteo.com/v1/forecast"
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
    await interaction.response.defer()
    latitude, longitude = CITIES[city]
    try:
        async with httpx.AsyncClient() as client:
            r = await client.get(API_URL, params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,wind_speed_10m",
            })
        r.raise_for_status()
    except httpx.HTTPError:
        await interaction.followup.send("Не вдалося отримати погоду", ephemeral=True)
        return
    current = r.json()["current"]
    embed = nextcord.Embed(title=f"Погода: {city}")
    embed.add_field(name="Температура", value=f"{current['temperature_2m']} °C")
    embed.add_field(name="Вітер", value=f"{current['wind_speed_10m']} км/год")
    await interaction.followup.send(embed=embed)


bot.run(TOKEN)

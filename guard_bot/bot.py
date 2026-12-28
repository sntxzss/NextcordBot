import os
import random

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
        "🛡️ Guard Bot — Dice Bot з обробкою помилок та обмеженнями.\n"
        "Автор: sntxzss\n"
        "Вміє: /roll, /choose, /coin, /ping, /boom."
    )


@bot.slash_command(description="Кинути кубик", guild_ids=[GUILD_ID])
async def roll(
    interaction: nextcord.Interaction,
    sides: int = nextcord.SlashOption(
        description="Кількість граней", min_value=2, max_value=100,
        default=6, required=False),
    count: int = nextcord.SlashOption(
        description="Кількість кубиків", min_value=1, max_value=10,
        default=1, required=False),
):
    rolls = [random.randint(1, sides) for _ in range(count)]
    await interaction.response.send_message(
        f"Кубики: {', '.join(map(str, rolls))} | Сума: {sum(rolls)}"
    )


@bot.slash_command(description="Вибрати випадковий варіант", guild_ids=[GUILD_ID])
async def choose(
    interaction: nextcord.Interaction,
    options: str = nextcord.SlashOption(description="Варіанти через кому"),
):
    variants = [v.strip() for v in options.split(",") if v.strip()]
    if len(variants) < 2:
        await interaction.response.send_message("Дай хоча б два варіанти через кому")
        return
    await interaction.response.send_message(f"Я вибираю: {random.choice(variants)}")


@bot.slash_command(description="Підкинути монетку", guild_ids=[GUILD_ID])
async def coin(
    interaction: nextcord.Interaction,
    guess: str = nextcord.SlashOption(
        description="Твоя ставка", choices={"Орел": "heads", "Решка": "tails"}),
):
    result = random.choice(["heads", "tails"])
    names = {"heads": "Орел", "tails": "Решка"}
    verdict = "Ти вгадав! 🎉" if guess == result else "Не вгадав 😅"
    await interaction.response.send_message(f"Випало: {names[result]}. {verdict}")


@bot.event
async def on_application_command_error(interaction: nextcord.Interaction, error: Exception):
    print(repr(getattr(error, "original", error)))
    await interaction.send("Щось пішло не так 😕", ephemeral=True)


@bot.slash_command(description="Навмисна помилка для перевірки", guild_ids=[GUILD_ID])
async def boom(interaction: nextcord.Interaction):
    raise ValueError("тест")


bot.run(TOKEN)

import math
import os
import random
import time

import nextcord
from dotenv import load_dotenv
from nextcord.ext import application_checks, commands

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID"))

DAILY_COOLDOWN = 60  # секунд

bot = commands.Bot()

coins = {}  # id користувача -> монети
last_daily = {}  # id користувача -> час останнього /daily


def seconds_left(user_id: int, store: dict[int, float], cooldown: float) -> float:
    """Скільки секунд лишилось чекати; 0.0, якщо вже можна."""
    if user_id not in store:
        return 0.0
    return max(0.0, cooldown - (time.monotonic() - store[user_id]))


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
        "Вміє: /roll, /choose, /coin, /ping, /boom, /clear, /daily."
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
    if isinstance(error, application_checks.ApplicationMissingPermissions):
        await interaction.send("Немає прав", ephemeral=True)
        return
    print(repr(getattr(error, "original", error)))
    await interaction.send("Щось пішло не так 😕", ephemeral=True)


@bot.slash_command(description="Навмисна помилка для перевірки", guild_ids=[GUILD_ID])
async def boom(interaction: nextcord.Interaction):
    raise ValueError("тест")


@bot.slash_command(description="Видалити останні повідомлення", guild_ids=[GUILD_ID])
@application_checks.has_permissions(manage_messages=True)
async def clear(
    interaction: nextcord.Interaction,
    amount: int = nextcord.SlashOption(
        description="Скільки повідомлень", min_value=1, max_value=20),
):
    await interaction.response.defer(ephemeral=True)
    deleted = await interaction.channel.purge(limit=amount)
    await interaction.followup.send(f"Видалено {len(deleted)}", ephemeral=True)


@bot.slash_command(description="Отримати 10 монет", guild_ids=[GUILD_ID])
async def daily(interaction: nextcord.Interaction):
    user_id = interaction.user.id
    left = seconds_left(user_id, last_daily, DAILY_COOLDOWN)
    if left > 0:
        await interaction.response.send_message(
            f"Зачекай ще {math.ceil(left)} с", ephemeral=True)
        return
    last_daily[user_id] = time.monotonic()
    coins[user_id] = coins.get(user_id, 0) + 10
    await interaction.response.send_message(f"+10 монет! Усього: {coins[user_id]}")


bot.run(TOKEN)

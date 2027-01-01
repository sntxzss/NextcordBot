import math
import os
import time

import nextcord
from dotenv import load_dotenv
from nextcord.ext import commands, tasks

from storage import load_reminders, save_reminders

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID"))

bot = commands.Bot()


@tasks.loop(seconds=30)
async def check_reminders():
    now = time.time()
    reminders = load_reminders()
    ready = [r for r in reminders if r["due"] <= now]
    rest = [r for r in reminders if r["due"] > now]
    save_reminders(rest)  # спершу зберігаємо, щоб не загубити нові /remind під час надсилання
    for r in ready:
        channel = bot.get_channel(r["channel_id"])
        if channel is None:
            print(f"Канал {r['channel_id']} недоступний, нагадування пропущено: {r['text']}")
            continue
        await channel.send(f"<@{r['user_id']}>, нагадування: {r['text']}")


@check_reminders.before_loop
async def before_check_reminders():
    await bot.wait_until_ready()

@bot.event
async def on_ready():
    print(f"Бот {bot.user} онлайн!")
    if not check_reminders.is_running():
        check_reminders.start()

@bot.slash_command(description="Нагадати через кілька хвилин", guild_ids=[GUILD_ID])
async def remind(
    interaction: nextcord.Interaction,
    minutes: int = nextcord.SlashOption(description="Через скільки хвилин", min_value=1, max_value=1440),
    text: str = nextcord.SlashOption(description="Про що нагадати", max_length=500),
):
    reminders = load_reminders()
    reminders.append({
        "user_id": interaction.user.id,
        "channel_id": interaction.channel_id,
        "due": time.time() + minutes * 60,
        "text": text,
    })
    save_reminders(reminders)
    await interaction.response.send_message(f"Нагадаю через {minutes} хв", ephemeral=True)

@bot.slash_command(description="Мої нагадування", guild_ids=[GUILD_ID])
async def reminders(interaction: nextcord.Interaction):
    now = time.time()
    mine = sorted(
        (r for r in load_reminders() if r["user_id"] == interaction.user.id),
        key=lambda r: r["due"])
    if not mine:
        await interaction.response.send_message("У тебе немає нагадувань", ephemeral=True)
        return
    lines = [f"• через {max(1, math.ceil((r['due'] - now) / 60))} хв: {r['text']}" for r in mine]
    await interaction.response.send_message("\n".join(lines), ephemeral=True)


bot.run(TOKEN)

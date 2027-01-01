import os
import time

import nextcord
from dotenv import load_dotenv
from nextcord.ext import commands

from storage import load_reminders, save_reminders

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID"))

bot = commands.Bot()


@bot.event
async def on_ready():
    print(f"Бот {bot.user} онлайн!")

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


bot.run(TOKEN)

import os

import nextcord
from dotenv import load_dotenv
from nextcord.ext import commands

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID"))

intents = nextcord.Intents.default()
intents.members = True
intents.message_content = True
bot = commands.Bot(intents=intents)


@bot.event
async def on_ready():
    print(f"Бот {bot.user} онлайн! Серверів: {len(bot.guilds)}")


@bot.event
async def on_member_join(member: nextcord.Member):
    channel = member.guild.system_channel
    if channel is not None:
        await channel.send(f"Ласкаво просимо, {member.mention}!")


@bot.event
async def on_message(message: nextcord.Message):
    if message.author.bot:
        return
    text = message.content.lower()
    if "привіт" in text or "hello" in text:
        await message.add_reaction("👋")


bot.run(TOKEN)

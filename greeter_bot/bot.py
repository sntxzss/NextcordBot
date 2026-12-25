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

greetings_count = {}  # id користувача -> кількість привітань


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
        user_id = message.author.id
        greetings_count[user_id] = greetings_count.get(user_id, 0) + 1
        await message.add_reaction("👋")


@bot.slash_command(description="Скільки разів вітались у чаті", guild_ids=[GUILD_ID])
async def greetings(interaction: nextcord.Interaction):
    total = sum(greetings_count.values())
    mine = greetings_count.get(interaction.user.id, 0)
    await interaction.response.send_message(f"Усього привітань: {total}, твоїх: {mine}")


@bot.event
async def on_member_remove(member: nextcord.Member):
    print(f"{member} вийшов із сервера {member.guild}")


bot.run(TOKEN)

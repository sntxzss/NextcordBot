import os

import nextcord
from dotenv import load_dotenv
from nextcord.ext import commands

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID"))

intents = nextcord.Intents.default()
intents.members = True
bot = commands.Bot(intents=intents)


@bot.event
async def on_ready():
    print(f"Бот {bot.user} онлайн!")


@bot.slash_command(description="Перевірити затримку бота", guild_ids=[GUILD_ID])
async def ping(interaction: nextcord.Interaction):
    await interaction.response.send_message(f"Pong! {round(bot.latency * 1000)} мс")


@bot.slash_command(description="Картка учасника", guild_ids=[GUILD_ID])
async def profile(
    interaction: nextcord.Interaction,
    member: nextcord.Member = nextcord.SlashOption(
        description="Учасник", required=False, default=None),
    private: bool = nextcord.SlashOption(
        description="Показати лише мені", required=False, default=False),
):
    member = member or interaction.user
    roles = [r.name for r in member.roles if r.name != "@everyone"]
    embed = nextcord.Embed(title=member.display_name)
    embed.set_thumbnail(url=member.display_avatar.url)
    embed.add_field(name="Приєднався", value=member.joined_at.strftime("%d.%m.%Y"))
    embed.add_field(name="ID", value=member.id)
    embed.add_field(name="Ролі", value=", ".join(roles) or "немає", inline=False)
    await interaction.response.send_message(embed=embed, ephemeral=private)


@bot.slash_command(description="Картка сервера", guild_ids=[GUILD_ID])
async def serverinfo(interaction: nextcord.Interaction):
    guild = interaction.guild
    embed = nextcord.Embed(title=guild.name)
    embed.add_field(name="Учасників", value=guild.member_count)
    embed.add_field(name="Створено", value=guild.created_at.strftime("%d.%m.%Y"))
    if guild.icon is not None:
        embed.set_thumbnail(url=guild.icon.url)
    await interaction.response.send_message(embed=embed)


bot.run(TOKEN)

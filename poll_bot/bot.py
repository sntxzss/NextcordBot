import os

import nextcord
from dotenv import load_dotenv
from nextcord.ext import commands

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID"))

bot = commands.Bot()


class PollView(nextcord.ui.View):
    def __init__(self, question: str):
        super().__init__(timeout=60)
        self.question = question
        self.yes = 0
        self.no = 0

    def text(self) -> str:
        return f"{self.question}\nТак: {self.yes} | Ні: {self.no}"


@bot.event
async def on_ready():
    print(f"Бот {bot.user} онлайн!")


@bot.slash_command(description="Створити голосування", guild_ids=[GUILD_ID])
async def poll(
    interaction: nextcord.Interaction,
    question: str = nextcord.SlashOption(description="Питання", max_length=300),
):
    view = PollView(question)
    await interaction.response.send_message(view.text(), view=view)


bot.run(TOKEN)

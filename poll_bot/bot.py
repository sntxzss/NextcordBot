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
        self.voters = set()
        self.message = None

    def text(self) -> str:
        return f"{self.question}\nТак: {self.yes} | Ні: {self.no}"

    async def already_voted(self, interaction: nextcord.Interaction) -> bool:
        """Запам'ятовує того, хто голосує; повторний голос відхиляє."""
        if interaction.user.id in self.voters:
            await interaction.response.send_message("Ти вже голосував", ephemeral=True)
            return True
        self.voters.add(interaction.user.id)
        return False

    @nextcord.ui.button(label="Так", style=nextcord.ButtonStyle.green)
    async def vote_yes(self, button: nextcord.ui.Button, interaction: nextcord.Interaction):
        if await self.already_voted(interaction):
            return
        self.yes += 1
        await interaction.response.edit_message(content=self.text(), view=self)

    @nextcord.ui.button(label="Ні", style=nextcord.ButtonStyle.red)
    async def vote_no(self, button: nextcord.ui.Button, interaction: nextcord.Interaction):
        if await self.already_voted(interaction):
            return
        self.no += 1
        await interaction.response.edit_message(content=self.text(), view=self)

    async def on_timeout(self):
        for button in self.children:
            button.disabled = True
        await self.message.edit(content=f"{self.text()}\nГолосування завершено", view=self)


@bot.event
async def on_ready():
    print(f"Бот {bot.user} онлайн!")


@bot.slash_command(description="Створити голосування", guild_ids=[GUILD_ID])
async def poll(
    interaction: nextcord.Interaction,
    question: str = nextcord.SlashOption(description="Питання", max_length=300),
):
    view = PollView(question)
    view.message = await interaction.response.send_message(view.text(), view=view)


bot.run(TOKEN)

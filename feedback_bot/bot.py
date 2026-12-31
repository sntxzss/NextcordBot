import os

import nextcord
from dotenv import load_dotenv
from nextcord.ext import commands

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID"))
FEEDBACK_CHANNEL_ID = int(os.getenv("FEEDBACK_CHANNEL_ID") or 0)

bot = commands.Bot()


class FeedbackModal(nextcord.ui.Modal):
    def __init__(self):
        super().__init__("Зворотний зв'язок")
        self.topic = nextcord.ui.TextInput(label="Тема", max_length=50)
        self.add_item(self.topic)
        self.rating = nextcord.ui.TextInput(label="Оцінка 1–5", max_length=1)
        self.add_item(self.rating)
        self.text = nextcord.ui.TextInput(
            label="Відгук", style=nextcord.TextInputStyle.paragraph, min_length=10)
        self.add_item(self.text)

    async def callback(self, interaction: nextcord.Interaction):
        rating = self.rating.value.strip()
        if not (rating.isdigit() and 1 <= int(rating) <= 5):
            await interaction.response.send_message(
                "Оцінка має бути числом від 1 до 5", ephemeral=True)
            return
        embed = nextcord.Embed(title=self.topic.value, description=self.text.value)
        embed.add_field(name="Оцінка", value="⭐" * int(rating))
        embed.set_footer(
            text=interaction.user.display_name, icon_url=interaction.user.display_avatar.url)
        channel = interaction.client.get_channel(FEEDBACK_CHANNEL_ID)
        if channel is None:
            await interaction.response.send_message(
                "Канал відгуків не налаштовано", ephemeral=True)
            return
        await channel.send(embed=embed)
        await interaction.response.send_message("Дякуємо!", ephemeral=True)

@bot.event
async def on_ready():
    print(f"Бот {bot.user} онлайн!")


@bot.slash_command(description="Залишити відгук", guild_ids=[GUILD_ID])
async def feedback(interaction: nextcord.Interaction):
    await interaction.response.send_modal(FeedbackModal())


bot.run(TOKEN)

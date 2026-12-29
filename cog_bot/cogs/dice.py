import random

import nextcord
from nextcord.ext import commands


class Dice(commands.Cog):
    @nextcord.slash_command(description="Кинути кубик")
    async def roll(
        self,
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

    @nextcord.slash_command(description="Вибрати випадковий варіант")
    async def choose(
        self,
        interaction: nextcord.Interaction,
        options: str = nextcord.SlashOption(description="Варіанти через кому"),
    ):
        variants = [v.strip() for v in options.split(",") if v.strip()]
        if len(variants) < 2:
            await interaction.response.send_message("Дай хоча б два варіанти через кому")
            return
        await interaction.response.send_message(f"Я вибираю: {random.choice(variants)}")


def setup(bot: commands.Bot):
    bot.add_cog(Dice())

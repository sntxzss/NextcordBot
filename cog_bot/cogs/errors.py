import nextcord
from nextcord.ext import application_checks, commands

from utils import make_embed

ERROR_COLOR = nextcord.Color.red()


class Errors(commands.Cog):
    @commands.Cog.listener()
    async def on_application_command_error(
        self, interaction: nextcord.Interaction, error: Exception
    ):
        if isinstance(error, application_checks.ApplicationMissingPermissions):
            await interaction.send(
                embed=make_embed("Немає прав", ERROR_COLOR), ephemeral=True)
            return
        print(repr(getattr(error, "original", error)))
        await interaction.send(
            embed=make_embed("Щось пішло не так 😕", ERROR_COLOR), ephemeral=True)

    @nextcord.slash_command(description="Навмисна помилка для перевірки")
    async def boom(self, interaction: nextcord.Interaction):
        raise ValueError("тест")


def setup(bot: commands.Bot):
    bot.add_cog(Errors())

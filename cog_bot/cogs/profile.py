import nextcord
from nextcord.ext import commands

from utils import make_embed


class Profile(commands.Cog):
    @nextcord.slash_command(description="Картка учасника")
    async def profile(
        self,
        interaction: nextcord.Interaction,
        member: nextcord.Member = nextcord.SlashOption(
            description="Учасник", required=False, default=None),
        private: bool = nextcord.SlashOption(
            description="Показати лише мені", required=False, default=False),
    ):
        member = member or interaction.user
        roles = [r.name for r in member.roles if r.name != "@everyone"]
        embed = make_embed(member.display_name)
        embed.set_thumbnail(url=member.display_avatar.url)
        embed.add_field(name="Приєднався", value=member.joined_at.strftime("%d.%m.%Y"))
        embed.add_field(name="ID", value=member.id)
        embed.add_field(name="Ролі", value=", ".join(roles) or "немає", inline=False)
        await interaction.response.send_message(embed=embed, ephemeral=private)

    @nextcord.slash_command(description="Картка сервера")
    async def serverinfo(self, interaction: nextcord.Interaction):
        guild = interaction.guild
        embed = make_embed(guild.name)
        embed.add_field(name="Учасників", value=guild.member_count)
        embed.add_field(name="Створено", value=guild.created_at.strftime("%d.%m.%Y"))
        if guild.icon is not None:
            embed.set_thumbnail(url=guild.icon.url)
        await interaction.response.send_message(embed=embed)


def setup(bot: commands.Bot):
    bot.add_cog(Profile())

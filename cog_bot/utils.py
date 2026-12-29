import nextcord


def make_embed(title: str, color: nextcord.Color | None = None) -> nextcord.Embed:
    return nextcord.Embed(title=title, color=color)

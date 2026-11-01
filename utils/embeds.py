import disnake
from disnake import Colour

def create_embed(
    title: str | None = None,
    description: str | None = None,
    color: Colour = disnake.Color.random()
) -> disnake.Embed:
    return disnake.Embed(title=title, description=description, color=color)
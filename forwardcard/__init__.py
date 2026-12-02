import discord
from typing import Final, Literal

from discord import app_commands
from redbot.core import commands
from redbot.core.bot import Red


class ForwardCard(commands.Cog):
    CHANNEL_ID: Final[int] = 1577525841888415934

    def __init__(self, bot: Red):
        self.bot = bot

    @app_commands.command(name="forwardcard")
    @app_commands.describe(
        card="Which type of card this is",
        message="The text of your card",
    )
    @app_commands.guild_only()
    async def forwardcard(
        self,
        interaction: discord.Interaction,
        card: Literal["white", "black"],
        message: str,
    ):
        channel = self.bot.get_channel(self.CHANNEL_ID)
        await channel.send(
            f"**{card.capitalize()} card** from **{interaction.user.mention}**: {message}",
            allowed_mentions=discord.AllowedMentions.none(),
        )
        await interaction.user.send(f"Your **{card.capitalize()} card** from **{interaction.user.mention}** card has been sent:\n> {message}")
        await interaction.response.send_message(
            f"A copy of your card was sent to your DMs",
            ephemeral=True,
        )
            


async def setup(bot: Red):
    await bot.add_cog(ForwardCard(bot))

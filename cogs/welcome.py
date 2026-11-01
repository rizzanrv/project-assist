import disnake
from disnake.ext import commands

from config import (
    MAIN_GUILD_ID, ROLE_UNVERIFIED,
    CHANNEL_WELCOME, CHANNEL_DM_WELCOME,
    CHANNEL_VERIFY, TELEGRAM_USERNAME
)
from utils.embeds import create_embed
from utils.photos import get_random_gta5_photo


class WelcomeCog(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member: disnake.Member):
        if member.guild.id != MAIN_GUILD_ID:
            return

        role = member.guild.get_role(ROLE_UNVERIFIED)
        if role:
            await member.add_roles(role, reason="Новый участник")

        ch = member.guild.get_channel(CHANNEL_WELCOME)
        if ch:
            emb = create_embed(
                title=f"Новый участник на сервере {member.guild.name}",
                description=f"{member.mention}\nID: {member.id}\nНик: {member.display_name}"
            )
            await ch.send(embed=emb)

        try:
            dm_emb = create_embed(
                description=(
                    f"Привет, {member.mention}!\n"
                    f"Добро пожаловать на **{member.guild.name}**!\n\n"
                    f"Для начала пройди верификацию в канале <#{CHANNEL_VERIFY}>\n"
                    "Если будут вопросы — пиши мне в ЛС."
                )
            )
            await member.send(embed=dm_emb)

            info_ch = member.guild.get_channel(CHANNEL_DM_WELCOME)
            if info_ch:
                emb2 = create_embed(
                    description=(
                        "В первую очередь тебе необходимо **верифицироваться**:\n"
                        f"<#{CHANNEL_VERIFY}>\n\n"
                        "После верификации тебе откроются все каналы сервера, включая чат и новости проекта.\n\n"
                        f"Telegram: https://t.me/{TELEGRAM_USERNAME}\n\n"
                        "Удачи на сервере!"
                    )
                )
                emb2.set_author(
                    name=f"{member.name}, добро пожаловать!",
                    icon_url=member.display_avatar.url
                )
                photo = get_random_gta5_photo()
                if photo:
                    emb2.set_image(url=photo)

                await info_ch.send(embed=emb2, content=member.mention)

        except disnake.HTTPException:
            pass
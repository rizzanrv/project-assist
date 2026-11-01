import disnake
from disnake.ext import commands

from config import (
    CHANNEL_SUPPORT_TICKETS,
    SUPPORT_MODAL_TITLE,
    SUPPORT_MODAL_TIMEOUT_SECONDS,
    SUPPORT_SUCCESS_EMBED_COLOR,
    SUPPORT_ERROR_EMBED_COLOR,
    SUPPORT_SUCCESS_MESSAGE,
    SUPPORT_ERROR_MESSAGE,
    SUPPORT_QUESTION_LABELS,
    SUPPORT_QUESTION_PLACEHOLDERS,
    SUPPORT_FIELD_MAX_LENGTHS,
)

from utils.embeds import create_embed


class SupportModal(disnake.ui.Modal):
    def __init__(self):
        components = [
            disnake.ui.TextInput(
                label=SUPPORT_QUESTION_LABELS["user_name"],
                placeholder=SUPPORT_QUESTION_PLACEHOLDERS["user_name"],
                custom_id="user_name",
                style=disnake.TextInputStyle.short,
                max_length=SUPPORT_FIELD_MAX_LENGTHS["user_name"],
                required=True,
            ),
            disnake.ui.TextInput(
                label=SUPPORT_QUESTION_LABELS["subject"],
                placeholder=SUPPORT_QUESTION_PLACEHOLDERS["subject"],
                custom_id="subject",
                style=disnake.TextInputStyle.short,
                max_length=SUPPORT_FIELD_MAX_LENGTHS["subject"],
                required=True,
            ),
            disnake.ui.TextInput(
                label=SUPPORT_QUESTION_LABELS["description"],
                placeholder=SUPPORT_QUESTION_PLACEHOLDERS["description"],
                custom_id="description",
                style=disnake.TextInputStyle.paragraph,
                max_length=SUPPORT_FIELD_MAX_LENGTHS["description"],
                required=True,
            ),
            disnake.ui.TextInput(
                label=SUPPORT_QUESTION_LABELS["screenshot"],
                placeholder=SUPPORT_QUESTION_PLACEHOLDERS["screenshot"],
                custom_id="screenshot",
                style=disnake.TextInputStyle.paragraph,
                max_length=SUPPORT_FIELD_MAX_LENGTHS["screenshot"],
                required=False,
            )
        ]

        super().__init__(
            title=SUPPORT_MODAL_TITLE,
            components=components,
            timeout=SUPPORT_MODAL_TIMEOUT_SECONDS,
        )

    async def callback(self, inter: disnake.ModalInteraction):
        try:
            fields = inter.text_values

            embed = create_embed(
                title="Новый запрос в техподдержку",
                description=f"**Отправитель:** {inter.author.mention}  ({inter.author.id})"
            )
            embed.set_thumbnail(url=inter.author.display_avatar.url)
            embed.timestamp = disnake.utils.utcnow()

            for custom_id, value in fields.items():
                label = SUPPORT_QUESTION_LABELS.get(custom_id, custom_id)
                embed.add_field(
                    name=label,
                    value=value.strip()[:1020] or "—",
                    inline=False
                )

            log_channel = inter.guild.get_channel(CHANNEL_SUPPORT_TICKETS)

            if log_channel is None:
                await inter.response.send_message(
                    embed=create_embed(
                        description="Канал технической поддержки не найден. Обратитесь к администрации.",
                        color=SUPPORT_ERROR_EMBED_COLOR
                    ),
                    ephemeral=True
                )
                return

            await log_channel.send(embed=embed)

            subject = fields.get("subject", "без темы")
            success_text = SUPPORT_SUCCESS_MESSAGE.format(subject=subject)

            await inter.response.send_message(
                embed=create_embed(
                    description=success_text,
                    color=SUPPORT_SUCCESS_EMBED_COLOR
                ),
                ephemeral=True
            )

        except disnake.HTTPException as http_err:
            await inter.response.send_message(
                embed=create_embed(
                    description=f"Ошибка Discord: {http_err}",
                    color=SUPPORT_ERROR_EMBED_COLOR
                ),
                ephemeral=True
            )
        except Exception as e:
            print(f"[Support] Ошибка в модальном окне: {type(e).__name__}: {e}")
            await inter.response.send_message(
                embed=create_embed(
                    description=SUPPORT_ERROR_MESSAGE,
                    color=SUPPORT_ERROR_EMBED_COLOR
                ),
                ephemeral=True
            )


class SupportCog(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.slash_command(
        name="support",
        description="Связаться с технической поддержкой"
    )
    @commands.guild_only()
    async def support(self, inter: disnake.AppCmdInter):
        """Открывает форму для обращения в техподдержку"""
        await inter.response.send_modal(SupportModal())

    @commands.Cog.listener()
    async def on_button_click(self, inter: disnake.MessageInteraction):
        if inter.component.custom_id == "support_button":
            await inter.response.send_modal(SupportModal())


def setup(bot: commands.Bot):
    bot.add_cog(SupportCog(bot))
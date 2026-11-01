import random
import disnake
from disnake.ext import commands

from config import (
    ROLE_UNVERIFIED, ROLE_VERIFIED,
    CHANNEL_VERIFY_LOG, VERIFICATION_MESSAGE_ID
)
from utils.embeds import create_embed


class VerifyModal(disnake.ui.Modal):
    def __init__(self, code: int):
        self.code = code
        super().__init__(
            title="Верификация",
            components=[
                disnake.ui.TextInput(
                    label=f"Введите код {code}",
                    placeholder=str(code),
                    custom_id="code",
                    style=disnake.TextInputStyle.short,
                    required=True
                )
            ],
            custom_id="verify_modal"
        )

    async def callback(self, inter: disnake.ModalInteraction):
        try:
            entered = int(inter.text_values["code"])
        except ValueError:
            await inter.response.send_message("Нужно ввести число.", ephemeral=True)
            return

        if entered != self.code:
            await inter.response.send_message("Неверный код. Попробуйте ещё раз.", ephemeral=True)
            return

        guild = inter.guild
        role_un = guild.get_role(ROLE_UNVERIFIED)
        role_ok = guild.get_role(ROLE_VERIFIED)

        if role_un:
            await inter.author.remove_roles(role_un, reason="Верификация пройдена")
        if role_ok:
            await inter.author.add_roles(role_ok, reason="Верификация пройдена")

        emb = create_embed(
            description=f"Вы успешно прошли верификацию!\nДоступ к каналам сервера **{guild.name}** открыт."
        )
        emb.set_thumbnail(url=inter.author.display_avatar.url)
        await inter.response.send_message(embed=emb, ephemeral=True)

        log_ch = guild.get_channel(CHANNEL_VERIFY_LOG)
        if log_ch:
            log_emb = create_embed(
                title=f"Verified: {inter.author}",
                description=(
                    f"Верефицированный пользователь: {inter.author.mention}\n"
                    f"ID: {inter.author.id}\n"
                    f"Verify Code: {self.code}"
                )
            )
            await log_ch.send(embed=log_emb)


class VerifyView(disnake.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @disnake.ui.button(label="Верификация", style=disnake.ButtonStyle.grey, custom_id="button1")
    async def btn_verify(self, button: disnake.ui.Button, inter: disnake.MessageInteraction):
        code = random.randint(1000, 9999)
        await inter.response.send_modal(VerifyModal(code))
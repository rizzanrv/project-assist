import os
from typing import Final
import dotenv

dotenv.load_dotenv()
TOKEN: Final[str] = os.getenv("BOT_TOKEN")

MAIN_GUILD_ID: Final[int] = 1236330652710862988
TELEGRAM_USERNAME: Final[str] = "gta5dm"

ROLE_UNVERIFIED: Final[int] = 1247518551913398334
ROLE_VERIFIED:   Final[int] = 1236337206378102904

ADMIN_ALLOWED_ROLES: Final[list[int]] = [
    1236331236478291999,
    1236331389536829561,
]

CHANNEL_WELCOME:       Final[int] = 1241768617218015307     # приветствие в общем чате
CHANNEL_VERIFY_LOG:    Final[int] = 1247513444005974096     # лог верификаций
CHANNEL_DM_WELCOME:    Final[int] = 1247835227896807484     # канал с приветствием в DM (или для embed)
CHANNEL_SUPPORT_TICKETS: Final[int] = 1249122153106772019   # логи обращений в поддержку
CHANNEL_VERIFY: Final[int] = 1247523800585601085              # канал с кнопкой верификации

VERIFICATION_MESSAGE_ID: Final[int] = 1247531253809287228   # сообщение с кнопкой верификации

UNSPLASH_ACCESS_KEY: Final[str] = os.getenv("UNSPLASH_API_KEY")

# 
# --- SUPPORT COG CONFIG ---
#

CHANNEL_SUPPORT_TICKETS: int = 1249122153106772019

SUPPORT_MODAL_TITLE = "Обращение в техническую поддержку"
SUPPORT_MODAL_TIMEOUT_SECONDS = 900   # 15 минут

SUPPORT_SUCCESS_EMBED_COLOR = 0x2ecc71      # зелёный #2ecc71
SUPPORT_ERROR_EMBED_COLOR   = 0xe74c3c      # красный #e74c3c

SUPPORT_SUCCESS_MESSAGE = (
    "Ваш запрос на тему **{subject}** успешно отправлен.\n"
    "С вами свяжутся в личных сообщениях в ближайшее время."
)

SUPPORT_ERROR_MESSAGE = (
    "Произошла ошибка при отправке обращения.\n"
    "Попробуйте позже или обратитесь к администрации напрямую."
)

SUPPORT_QUESTION_LABELS = {
    "user_name":    "Ваш внутриигровой Static ID и логин/ник",
    "subject":      "Тема запроса",
    "description":  "Описание проблемы",
    "screenshot":   "Доказательства / ссылки / скриншоты / видео"
}

SUPPORT_QUESTION_PLACEHOLDERS = {
    "user_name":    "123456 | Ник в игре",
    "subject":      "Например: Бан, читеры, баг с машиной...",
    "description":  "Опишите подробно: что произошло, когда, кто был замешан...",
    "screenshot":   "Вставьте ссылку: imgur / youtube / discord ..."
}

SUPPORT_FIELD_MAX_LENGTHS = {
    "user_name":    100,
    "subject":      120,
    "description":  1500,
    "screenshot":   500,
}
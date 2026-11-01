import disnake
from disnake.ext import commands
import logging

from config import TOKEN, VERIFICATION_MESSAGE_ID, MAIN_GUILD_ID
from cogs.verification import VerifyView

logger = logging.getLogger('BOT')
logger.setLevel(logging.INFO)
file_handler = logging.FileHandler('logs.log', encoding='utf-8', mode='w')
file_handler.setFormatter(logging.Formatter('%(asctime)s [%(levelname)s] %(name)s: %(message)s'))
logger.addHandler(file_handler)

intents = disnake.Intents.all()

bot = commands.Bot(
    command_prefix="/",
    intents=intents,
    help_command=None,
    test_guilds=[MAIN_GUILD_ID]
)


@bot.event
async def on_ready():
    print(f"Bot запущен: {bot.user} | {len(bot.guilds)} серверов")

    bot.add_view(VerifyView(), message_id=VERIFICATION_MESSAGE_ID)
    print("Persistent Verify button добавлен")


COGS = [
    "cogs.verification",
    "cogs.welcome",
    "cogs.support"
]

for cog in COGS:
    bot.load_extension(cog)


bot.run(TOKEN)
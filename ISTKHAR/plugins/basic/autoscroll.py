from pyrogram import filters, Client
from pyrogram.types import Message

from ISTKHAR.plugins.help import add_command_help

the_regex = r"^r\/([^\s\/])+"

f = filters.chat([])

@Client.on_message(f & filters.incoming, group=2)
async def auto_read(bot: Client, message: Message):
    await bot.read_chat_history(message.chat.id)


@Client.on_message(filters.command("autoscroll", ".") & filters.me)
async def add_to_auto_read(bot: Client, message: Message):
    if message.chat.id in f:
        f.remove(message.chat.id)
        await message.edit("Autoscroll deactivated")
    else:
        f.add(message.chat.id)
        await message.edit("Autoscroll activated")


add_command_help(
    "autoscroll",
    [
        [
            ".autoscroll",
            "Send .autoscroll in any chat to automatically read all sent messages until you call "
            "autoscroll again. This is useful if you have Telegram open on another screen.",
        ],
    ],
)

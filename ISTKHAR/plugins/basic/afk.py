import asyncio
from datetime import datetime

import humanize
from pyrogram import filters, Client, enums
from pyrogram.types import Message

from ISTKHAR.helper.PyroHelpers import GetChatID, ReplyCheck
from ISTKHAR.plugins.help import add_command_help

AFK = False
AFK_REASON = ""
AFK_TIME = ""
USERS = {}
GROUPS = {}


def subtract_time(start, end):
    subtracted = humanize.naturaltime(start - end)
    return str(subtracted)


@Client.on_message(
    ((filters.group & filters.mentioned) | filters.private) & ~filters.me & ~filters.service & ~filters.bot, group=3
)
async def collect_afk_messages(bot: Client, message: Message):
    if AFK:
        last_seen = subtract_time(datetime.now(), AFK_TIME)
        is_group = True if message.chat.type in (enums.ChatType.SUPERGROUP, enums.ChatType.GROUP) else False
        CHAT_TYPE = GROUPS if is_group else USERS

        if GetChatID(message) not in CHAT_TYPE:
            text = (
                f"`Beep boop. This is an automated message.\n"
                f"I am not available right now.\n"
                f"Last seen: {last_seen}\n"
                f"Reason: ```{AFK_REASON.upper()}```\n"
                f"See you after I'm done doing whatever I'm doing.`"
            )
            await bot.send_message(
                chat_id=GetChatID(message),
                text=text,
                reply_to_message_id=ReplyCheck(message),
            )
            CHAT_TYPE[GetChatID(message)] = 1
            return
        CHAT_TYPE[GetChatID(message)] += 1


@Client.on_message(filters.command("afk", ".") & filters.me, group=3)
async def afk_set(bot: Client, message: Message):
    global AFK_REASON, AFK, AFK_TIME

    cmd = message.command
    afk_text = ""

    if len(cmd) > 1:
        afk_text = " ".join(cmd[1:])

    if isinstance(afk_text, str):
        AFK_REASON = afk_text

    AFK = True
    AFK_TIME = datetime.now()

    await message.delete()


@Client.on_message(filters.command("afk", "!") & filters.me, group=3)
async def afk_unset(bot: Client, message: Message):
    global AFK, AFK_TIME, AFK_REASON, USERS, GROUPS

    if AFK:
        last_seen = subtract_time(datetime.now(), AFK_TIME).replace("ago", "").strip()
        await message.edit(
            f"`While you were away (for {last_seen}), you received {sum(USERS.values()) + sum(GROUPS.values())} "
            f"messages from {len(USERS) + len(GROUPS)} chats`"
        )
        AFK = False
        AFK_TIME = ""
        AFK_REASON = ""
        USERS = {}
        GROUPS = {}
        await asyncio.sleep(5)

    await message.delete()

@Client.on_message(filters.me, group=4)
async def auto_afk_unset(bot: Client, message: Message):
    global AFK, AFK_TIME, AFK_REASON, USERS, GROUPS
    if not AFK or (message.text or "").split(" ", 1)[0].lower() in {".afk", "!afk"}:
        return
    last_seen = subtract_time(datetime.now(), AFK_TIME).replace("ago", "").strip()
    count = sum(USERS.values()) + sum(GROUPS.values())
    chats = len(USERS) + len(GROUPS)
    AFK = False
    AFK_TIME = ""
    AFK_REASON = ""
    USERS = {}
    GROUPS = {}
    reply = await message.reply(f"`While you were away (for {last_seen}), you received {count} messages from {chats} chats.`")
    await asyncio.sleep(5)
    await reply.delete()


add_command_help(
    "afk",
    [
        [".afk", "Activates AFK mode with reason as anything after .afk\nUsage: ```.afk <reason>```"],
        ["!afk", "Deactivates AFK mode."],
    ],
)

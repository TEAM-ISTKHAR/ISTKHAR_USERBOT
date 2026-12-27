from ISTKHAR import app, API_ID, API_HASH
from config import ALIVE_PIC, OWNER_ID
from pyrogram import filters
import os
import re
import asyncio
import time
from pyrogram import *
from pyrogram.types import * 

PHONE_NUMBER_TEXT = (
    "╭────── ˹ ɪɴғᴏʀᴍᴀᴛɪᴏɴ ˼ ──── ⚘\n┆⚘ ʜᴇʏ, ɪ ᴀᴍ : [˹ 🅸sᴛᴋʜᴀʀ 🅤sᴇʀʙᴏᴛ ˼](https://t.me/ISTKHAR_USERBOT)\n┆⚘ ᴍᴏʀᴇ ᴀɴɪᴍᴀᴛɪᴏɴ,ғᴜɴ\n┊⚘ ᴘᴏᴡᴇʀғᴜʟ & ᴜsᴇғᴜʟ ᴜsᴇʀʙᴏᴛ\n╰───────────────────────\n────────────────────────\n❍ нσɯ тσ υʂҽ тнιʂ вσᴛ - [ᴛɪᴘs ʜᴇʀᴇ](https://t.me/+6sKyj7Lma1k2MDFl/178) \n────────────────────────\n❍ ʂҽʂʂισɳʂ ɠҽɳ вσᴛ ⁚ [sᴇssɪᴏɴ-ʙᴏᴛ](https://t.me/KING_STRING_SESSION_BOT) \n────────────────────────\n❍ ¢ℓσɳҽ вσт ⁚ /clone [ ʂᴛɾιɳg ʂҽʂʂισɳ ]\n────────────────────────\n❍ ᴘσɯҽɾҽᴅ ʙу ⏤‌‌‌‌  [˹ ᴘᴜʀᴠɪ-ᴍᴜsɪᴄ ™˼𓅂](https://t.me/+6sKyj7Lma1k2MDFl) \n────────────────────────"
)

@app.on_message(filters.command("start") & filters.private)
async def hello(client: app, message):
    buttons = [
           [InlineKeyboardButton("📚 Help & Commands", callback_data="hp:open")],
           [
                InlineKeyboardButton("˹ ᴏᴡɴᴇʀ ˼", url="https://t.me/ll_THUNDER_lll"),
                InlineKeyboardButton("˹ ᴜᴘᴅᴀᴛᴇ ˼", url="https://t.me/PURVI_SUPPORT"),
            ],
            [
                InlineKeyboardButton("˹ sᴜᴘᴘᴏʀᴛ ˼", url="https://t.me/+6sKyj7Lma1k2MDFl"),
                InlineKeyboardButton("˹ ᴍᴜsɪᴄ ˼", url="https://t.me/purvi_music_bot"),
            ],
            ]
    reply_markup = InlineKeyboardMarkup(buttons)
    try:
        await client.send_photo(message.chat.id, ALIVE_PIC, caption=PHONE_NUMBER_TEXT, reply_markup=reply_markup)
    except Exception:
        await message.reply_text(PHONE_NUMBER_TEXT, reply_markup=reply_markup, disable_web_page_preview=True)

@app.on_message(filters.command("clone") & filters.private & filters.user(OWNER_ID))
async def clone(bot: app, msg: Message):
    # Authentication belongs in the private deployment configuration, not chat.
    if len(msg.command) > 1:
        try:
            await msg.delete()
        except Exception:
            pass
    await bot.send_message(msg.chat.id, "Set your own STRING_SESSION1 (or another personal session) in the hosting environment and restart. Never send a session string in Telegram chat.")

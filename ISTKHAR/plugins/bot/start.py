from ISTKHAR import app, API_ID, API_HASH
from config import ALIVE_PIC, OWNER_ID
from pyrogram import filters
import os
import re
import asyncio
import time
from pyrogram import *
from pyrogram.types import *
from ISTKHAR.helper.button_style import menu_button, apply_button_colors

PHONE_NUMBER_TEXT = (
    "╭────── ˹ ɪɴғᴏʀᴍᴀᴛɪᴏɴ ˼ ──── ⚘\n┆⚘ ʜᴇʏ, ɪ ᴀᴍ : [˹ 🅸sᴛᴋʜᴀʀ 🅤sᴇʀʙᴏᴛ ˼](https://t.me/ISTKHAR_USERBOT)\n┆⚘ ᴍᴏʀᴇ ᴀɴɪᴍᴀᴛɪᴏɴ,ғᴜɴ\n┊⚘ ᴘᴏᴡᴇʀғᴜʟ & ᴜsᴇғᴜʟ ᴜsᴇʀʙᴏᴛ\n╰───────────────────────\n────────────────────────\n❍ нσɯ тσ υʂҽ тнιʂ вσᴛ - [ᴛɪᴘs ʜᴇʀᴇ](https://t.me/+6sKyj7Lma1k2MDFl/178) \n────────────────────────\n❍ ʂҽʂʂισɳʂ ɠҽɳ вσᴛ ⁚ [sᴇssɪᴏɴ-ʙᴏᴛ](https://t.me/KING_STRING_SESSION_BOT) \n────────────────────────\n❍ ¢ℓσɳҽ вσт ⁚ /clone [ ʂᴛɾιɳg ʂҽʂʂισɳ ]\n────────────────────────\n❍ ᴘσɯҽɾҽᴅ ʙу ⏤‌‌‌‌  [˹ ᴘᴜʀᴠɪ-ᴍᴜsɪᴄ ™˼𓅂](https://t.me/+6sKyj7Lma1k2MDFl) \n────────────────────────"
)

@app.on_message(filters.command("start") & filters.private)
async def hello(client: app, message):
    buttons = [
        [menu_button("Help & Commands", callback_data="hp:open")],
        [menu_button("How to Use", callback_data="hp:open-guide"),
         menu_button("Support", url="https://t.me/+6sKyj7Lma1k2MDFl")],
        [menu_button("Owner", url="https://t.me/ll_THUNDER_lll"),
         menu_button("Update", url="https://t.me/PURVI_SUPPORT")],
        [menu_button("Setup Guide", callback_data="hp:open-setup")],
        [menu_button("Music", url="https://t.me/purvi_music_bot")],
    ]
    reply_markup = InlineKeyboardMarkup(buttons)
    try:
        sent = await client.send_photo(message.chat.id, ALIVE_PIC, caption=PHONE_NUMBER_TEXT, reply_markup=reply_markup)
    except Exception:
        sent = await message.reply_text(PHONE_NUMBER_TEXT, reply_markup=reply_markup, disable_web_page_preview=True)
    await apply_button_colors(sent, reply_markup)

@app.on_message(filters.command("clone") & filters.private & filters.user(OWNER_ID))
async def clone(bot: app, msg: Message):
    # Authentication belongs in the private deployment configuration, not chat.
    if len(msg.command) > 1:
        try:
            await msg.delete()
        except Exception:
            pass
    await bot.send_message(msg.chat.id, "Set your own STRING_SESSION1 (or another personal session) in the hosting environment and restart. Never send a session string in Telegram chat.")

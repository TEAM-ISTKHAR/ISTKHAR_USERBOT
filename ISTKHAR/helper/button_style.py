"""Presentation helpers for the companion bot, compatible with Pyrogram 2."""
import string

import aiohttp
from pyrogram.types import InlineKeyboardButton

_BOLD = str.maketrans(
    string.ascii_uppercase,
    "".join(chr(0x1D5D4 + index) for index in range(26)),
)


def bold_label(text):
    """Use a readable sans-serif bold display label, without changing commands."""
    return text.upper().translate(_BOLD)


def menu_button(text, *, callback_data=None, url=None):
    return InlineKeyboardButton(bold_label(text), callback_data=callback_data, url=url)


def button_color(button):
    """Telegram's supported button styles, selected by action (not label text)."""
    data = getattr(button, "callback_data", None) or ""
    if data == "hp:close":
        return "danger"
    if data in {"hp:open", "hp:home", "hp:setup", "hp:open-setup"}:
        return "success"
    if data.startswith("hp:cat:"):
        return {
            "profile": "success", "afk": "success", "stickers": "primary",
            "translate": "primary", "chat": "primary", "pm": "success",
            "status": "success", "fun": "primary", "utilities": "primary",
            "more": "primary",
        }.get(data[7:], "primary")
    url = getattr(button, "url", None)
    if url:
        if url in {"https://t.me/ll_THUNDER_lll", "https://t.me/+6sKyj7Lma1k2MDFl"}:
            return "danger"
        return "primary"
    if data == "hp:noop":
        return None
    return "primary"


def colored_markup(markup):
    """Serialize this menu's callback/URL buttons for the HTTP Bot API."""
    rows = []
    for row in markup.inline_keyboard:
        result = []
        for button in row:
            item = {"text": button.text}
            if button.callback_data is not None:
                item["callback_data"] = button.callback_data
            elif button.url is not None:
                item["url"] = button.url
            else:
                raise ValueError("Unsupported menu button")
            color = button_color(button)
            if color:
                item["style"] = color
            result.append(item)
        rows.append(result)
    return {"inline_keyboard": rows}


async def apply_button_colors(message, markup):
    """Upgrade a sent/edited private bot menu; leave the working keyboard on failure.

    Pyrogram 2 predates button colors. The official Bot API can style the same
    message without changing the existing MTProto session or callback handlers.
    Only reply markup is edited; no updates are polled or webhooks changed.
    """
    from config import BOT_TOKEN

    if not BOT_TOKEN or message is None:
        return False
    try:
        payload = {
            "chat_id": message.chat.id,
            "message_id": message.id,
            "reply_markup": colored_markup(markup),
        }
        timeout = aiohttp.ClientTimeout(total=4)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.post(
                f"https://api.telegram.org/bot{BOT_TOKEN}/editMessageReplyMarkup",
                json=payload,
            ) as response:
                result = await response.json()
                return response.status == 200 and result.get("ok") is True
    except (aiohttp.ClientError, TimeoutError, ValueError, AttributeError):
        # Never log the request URL, which contains the bot token.
        return False

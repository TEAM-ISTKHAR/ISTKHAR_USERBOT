import asyncio
import io

from pyrogram import Client, filters, enums
from pyrogram.types import Message
from py_trans import Async_PyTranslator

from ISTKHAR.plugins.help import add_command_help

ENGINES = {"google": "google", "my_memory": "my_memory", "translate_com": "translate_com", "translate_dict": "translate_dict"}


def translation_arguments(message):
    args = list(message.command[1:])
    if not args:
        return None
    language = args.pop(0)
    engine = args.pop(0).lower() if args and args[0].lower() in ENGINES else "google"
    reply = message.reply_to_message
    text = " ".join(args) or ((reply.text or reply.caption) if reply else None)
    if not text:
        return None
    return language, engine, text


@Client.on_message(filters.command(["tr", "translate"], ".") & filters.me)
async def pytrans_tr(_, message: Message):
    args = translation_arguments(message)
    status = await message.edit("`Processing...`")
    if not args:
        return await status.edit("Usage: .tr hi Hello, or reply to text with .tr hi")
    language, engine, text = args
    try:
        translator = Async_PyTranslator(connection_check=False)
        result = await asyncio.wait_for(getattr(translator, ENGINES[engine])(text, language), timeout=25)
        if result.get("status") != "success" or not result.get("translation"):
            raise ValueError("empty translation")
        translated = f"Translation Engine: {result.get('engine', engine)}\nTranslated to: {result.get('dest', language)}\n\n{result['translation']}"
    except Exception:
        return await status.edit("Translation service unavailable. Check the language code or try again.")
    if len(translated) > 4000:
        document = io.BytesIO(translated.encode("utf-8"))
        document.name = "translated.txt"
        await status.reply_document(document)
        await status.delete()
    else:
        await status.edit(translated, parse_mode=enums.ParseMode.DISABLED)


add_command_help("translate", [[".tr", "Translate text or a replied text/caption: .tr hi Hello"]])

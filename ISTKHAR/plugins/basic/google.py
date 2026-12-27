import asyncio

from googlesearch import search
from pyrogram import Client, filters, enums
from pyrogram.types import Message

from ISTKHAR.helper.basic import edit_or_reply
from ISTKHAR.plugins.help import add_command_help


def googlesearch(query):
    return list(search(query, num_results=8, advanced=True, timeout=10))


@Client.on_message(filters.command(["gs", "google"], ".") & filters.me)
async def gs(client: Client, message: Message):
    status = await edit_or_reply(message, "`Processing...`")
    if len(message.command) < 2:
        return await status.edit("Give a query to search.")
    try:
        results = await asyncio.to_thread(googlesearch, " ".join(message.command[1:]))
    except Exception:
        return await status.edit("Google search is temporarily unavailable.")
    if not results:
        return await status.edit("No results found.")
    lines = []
    for result in results:
        lines.append(f"{result.title or result.url}\n{result.url}\n{(result.description or '')[:200]}")
    await status.edit("\n\n".join(lines)[:4000], parse_mode=enums.ParseMode.DISABLED, disable_web_page_preview=True)


add_command_help("google", [["google", "Search Google for results."]])

from html import escape

from pyrogram import Client, enums, filters
from pyrogram.types import Message

from ISTKHAR import app, CMD_HELP
from ISTKHAR.helper.help_menu import help_action, render_menu
from ISTKHAR.personal_plugins import clean_help


async def edit_or_reply(message: Message, *args, **kwargs) -> Message:
    action = message.edit_text if message.outgoing else message.reply_text
    return await action(*args, **kwargs)


@Client.on_message(filters.command(["help", "helpme", "plugins", "modules"], ".") & filters.me)
async def module_help(client: Client, message: Message):
    clean_help(CMD_HELP)
    arg = " ".join(message.command[1:]).strip()
    try:
        bot_username = (await app.get_me()).username
        if not bot_username:
            raise RuntimeError("Companion bot has no username")
        result = await client.get_inline_bot_results(bot=bot_username, query="helper" + (" " + arg if arg else ""))
        if not result.results:
            raise RuntimeError("Inline help unavailable")
        await client.send_inline_bot_result(message.chat.id, result.query_id, result.results[0].id)
    except Exception:
        # Fallback still provides the requested module and an accessible /help route.
        action = help_action(CMD_HELP, arg) if arg else "hp:home"
        content, _ = render_menu(CMD_HELP, action)
        if arg:
            matching = next((k for k in CMD_HELP if k.lower() == arg.lower()), None)
            if matching:
                for command, description in list(CMD_HELP[matching].items())[:15]:
                    line = f"\n\n<code>{escape(command if str(command).startswith(('.', '!', '#')) else '.' + str(command))}</code>\n{escape(str(description))}"
                    if len(content) + len(line) > 3400:
                        break
                    content += line
        content += "\n\nOpen the companion bot and send /help for clickable buttons."
        await edit_or_reply(message, content, parse_mode=enums.ParseMode.HTML, disable_web_page_preview=True)
        return
    try:
        await message.delete()
    except Exception:
        pass




def add_command_help(module_name, commands):
    command_dict = CMD_HELP.setdefault(module_name, {})
    for item in commands:
        if len(item) >= 2:
            command_dict[item[0]] = item[1]

import traceback

from pyrogram import Client, filters
from pyrogram.errors import MessageDeleteForbidden
from pyrogram.types import CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup

from ISTKHAR import CMD_HELP, app
from ISTKHAR.helper.data import Data
from ISTKHAR.helper.inline import cb_wrapper, paginate_help
from ISTKHAR.helper.help_menu import home, render_menu
from ISTKHAR.helper.button_style import apply_button_colors
from ISTKHAR.personal_plugins import clean_help
from pyrogram.enums import ParseMode
from ISTKHAR import ids as users

@app.on_callback_query(filters.regex(r"^(helper|close|close_help|closed|make_basic_button)$"), group=1)
async def _callbacks(_, callback_query: CallbackQuery):
    if not callback_query.from_user or callback_query.from_user.id not in users:
        return await callback_query.answer("Only the personal account can use this menu.", show_alert=True)
    query = (callback_query.data or "").lower()
    bot_me = await app.get_me()
    if query == "helper":
        content, markup = home(CMD_HELP)
        await app.edit_inline_text(callback_query.inline_message_id, content,
                                   parse_mode=ParseMode.HTML, reply_markup=markup)
        await callback_query.answer()
    elif query == "close":
        await app.edit_inline_text(callback_query.inline_message_id, "**— CLOSED**")
        return
    elif query == "close_help":
        if callback_query.from_user.id not in users:
           return
        await app.edit_inline_text(
            callback_query.inline_message_id,
            "**— CLOSED MENU HELP**",
            reply_markup=InlineKeyboardMarkup(Data.reopen),
        )
        return
    elif query == "closed":
        try:
            await callback_query.message.delete()
        except BaseException:
            pass
        try:
            await callback_query.message.reply_to_message.delete()
        except BaseException:
            pass
    elif query == "make_basic_button":
        try:
            bttn = paginate_help(0, CMD_HELP, "helpme")
            await app.edit_inline_text(
                callback_query.inline_message_id,
                Data.text_help_menu,
                reply_markup=InlineKeyboardMarkup(bttn),
            )
        except Exception as e:
            e = traceback.format_exc()
            print(e, "Callbacks")


@app.on_callback_query(filters.regex("ub_modul_(.*)"))
@cb_wrapper
async def on_plug_in_cb(_, callback_query: CallbackQuery):
    modul_name = callback_query.matches[0].group(1)
    commands = CMD_HELP.get(modul_name)
    if not commands:
        return await callback_query.answer("Module is unavailable.", show_alert=True)
    this_command = f"──「 **Help For {str(modul_name).upper()}** 」──\n\n"
    for x in commands:
        this_command += f"  •  **Command:** `.{str(x)}`\n  •  **Function:** `{str(commands[x])}`\n\n"
    this_command += "© @ll_THUNDER_lll"
    bttn = [
        [InlineKeyboardButton(text="Return", callback_data="reopen")],
    ]
    reply_pop_up_alert = (
        this_command
        if this_command is not None
        else f"{module_name} No documentation has been written for the module."
    )
    await app.edit_inline_text(
        callback_query.inline_message_id,
        reply_pop_up_alert,
        reply_markup=InlineKeyboardMarkup(bttn),
    )


@app.on_callback_query(filters.regex("reopen"))
@cb_wrapper
async def reopen_in_cb(_, callback_query: CallbackQuery):
    buttons = paginate_help(0, CMD_HELP, "helpme")
    await app.edit_inline_text(
        callback_query.inline_message_id,
        Data.text_help_menu,
        reply_markup=InlineKeyboardMarkup(buttons),
    )


@app.on_callback_query(filters.regex(r"helpme_prev\((.+?)\)"))
@cb_wrapper
async def on_plug_prev_in_cb(_, callback_query: CallbackQuery):
    current_page_number = int(callback_query.matches[0].group(1))
    buttons = paginate_help(current_page_number - 1, CMD_HELP, "helpme")
    await app.edit_inline_text(
        callback_query.inline_message_id,
        Data.text_help_menu,
        reply_markup=InlineKeyboardMarkup(buttons),
    )


@app.on_callback_query(filters.regex(r"helpme_next\((.+?)\)"))
@cb_wrapper
async def on_plug_next_in_cb(_, callback_query: CallbackQuery):
    current_page_number = int(callback_query.matches[0].group(1))
    buttons = paginate_help(current_page_number + 1, CMD_HELP, "helpme")
    await app.edit_inline_text(
        callback_query.inline_message_id,
        Data.text_help_menu,
        reply_markup=InlineKeyboardMarkup(buttons),
    )



@app.on_message(filters.command("help") & filters.private)
async def public_help(client, message):
    clean_help(CMD_HELP)
    content, markup = home(CMD_HELP)
    sent = await message.reply_text(content, parse_mode=ParseMode.HTML, reply_markup=markup,
                                    disable_web_page_preview=True)
    await apply_button_colors(sent, markup)


@app.on_callback_query(filters.regex(r"^hp:"))
async def help_panel_callback(client, callback_query):
    """All visitors can browse docs, no account action is exposed."""
    action = callback_query.data or ""
    if action == "hp:noop":
        await callback_query.answer()
        return
    clean_help(CMD_HELP)
    route = {"hp:open": "hp:home", "hp:open-guide": "hp:guide", "hp:open-setup": "hp:setup"}.get(action, action)
    content, markup = render_menu(CMD_HELP, route)
    try:
        if callback_query.message and action in {"hp:open", "hp:open-guide", "hp:open-setup"}:
            sent = await callback_query.message.reply_text(content, parse_mode=ParseMode.HTML,
                                                          reply_markup=markup,
                                                          disable_web_page_preview=True)
            await apply_button_colors(sent, markup)
        elif callback_query.inline_message_id:
            await client.edit_inline_text(callback_query.inline_message_id, content,
                                          parse_mode=ParseMode.HTML, reply_markup=markup,
                                          disable_web_page_preview=True)
        elif callback_query.message:
            await callback_query.message.edit_text(content, parse_mode=ParseMode.HTML,
                                                   reply_markup=markup,
                                                   disable_web_page_preview=True)
            await apply_button_colors(callback_query.message, markup)
        await callback_query.answer()
    except Exception as exc:
        from pyrogram.errors import MessageNotModified
        if not isinstance(exc, MessageNotModified):
            await callback_query.answer("Menu could not be updated. Open /help again.", show_alert=True)
        else:
            await callback_query.answer()

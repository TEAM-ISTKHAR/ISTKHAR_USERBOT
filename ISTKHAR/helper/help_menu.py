"""Read-only, paginated help menu for the personal userbot."""

from html import escape
from math import ceil

from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from ISTKHAR.helper.button_style import menu_button

CATEGORIES = {
    "profile": ("Profile", ("profile", "Autopic", "info", "sudos")),
    "afk": ("AFK", ("afk", "autoscroll")),
    "stickers": ("Stickers", ("sticker", "stickers", "memify", "tiny", "quotly", "pats")),
    "translate": ("Translate", ("translate", "dictionary")),
    "chat": ("Chat", ("admin", "tag", "locks", "mention", "invite", "joinleave", "create", "purge", "vctools")),
    "pm": ("PM Guard", ("antipm",)),
    "status": ("Status", ("ping", "start", "stats")),
    "fun": ("Fun", ("animation", "emoji", "text")),
    "utilities": ("Tools", ("carbon", "git", "google", "metrics", "paste", "unsplash", "upload", "weather")),
}

MODULE_NAMES = {
    "admin": "Administration", "tag": "Admin & bot list", "sticker": "Sticker tools",
    "stickers": "Fun stickers", "start": "Alive & uptime", "antipm": "PM Guard",
    "quotly": "Quotes", "pats": "Pat stickers", "tiny": "Resize stickers",
    "memify": "Meme stickers", "vctools": "Voice chat", "info": "Account & chat info",
    "sudos": "Sudo list", "git": "Git tools", "Autopic": "Auto profile photo",
}

PAGE_SIZE = 8


def _button(text, data, *, command=False):
    if command:
        return InlineKeyboardButton(text, callback_data=data)
    return menu_button(text, callback_data=data)


def _rows(buttons, width=2):
    return [buttons[i:i + width] for i in range(0, len(buttons), width)]


def _markup(rows):
    return InlineKeyboardMarkup(rows)


def _title(s):
    return MODULE_NAMES.get(s, s.replace("_", " ").title())


def _format(command):
    # Help keys sometimes already include a command prefix, e.g. !afk.
    text = str(command).replace("`", "").replace("__", "").strip()
    return text if not text or text.startswith((".", "!", "#", "-", ";")) else "." + text


def _label(command):
    name = _format(command)
    return name if len(name) <= 42 else name[:39] + "…"


def _description(text):
    # Existing descriptions are Markdown; render their text safely in HTML.
    return escape(str(text).replace("`", "").replace("**", "").replace("__", "")[:750])


def _modules(help_map, category):
    if category == "more":
        known = {key for _, group in CATEGORIES.values() for key in group}
        return [key for key, value in sorted(help_map.items()) if key not in known and value]
    if category not in CATEGORIES:
        return []
    return [key for key in CATEGORIES[category][1] if help_map.get(key)]


def home(help_map):
    items = [_button(label, f"hp:cat:{key}") for key, (label, _) in CATEGORIES.items()
             if _modules(help_map, key) or key == "pm"]
    if _modules(help_map, "more"):
        items.append(_button("More", "hp:cat:more"))
    rows = _rows(items, width=3)
    rows.append([_button("How to use", "hp:guide"), _button("Close", "hp:close")])
    total = sum(len(commands) for commands in help_map.values())
    text = (
        "<b>ISTKHAR USERBOT — HELP &amp; COMMANDS</b>\n"
        "<b>Available Modules</b> • Select a category below.\n"
        f"Prefix: <code>.</code>  •  Commands: <code>{total}</code>"
    )
    return text, _markup(rows)


def category_menu(help_map, category):
    if category not in CATEGORIES and category != "more":
        return home(help_map)
    title = CATEGORIES[category][0] if category in CATEGORIES else "More"
    mods = _modules(help_map, category)
    if len(mods) == 1:
        return module_menu(help_map, mods[0])
    if category == "pm" and not mods:
        text = "<b>🛡 PM Guard</b>\n\nRequires a configured MongoDB connection (MONGO_URL)."
    else:
        text = f"<b>{escape(title)}</b>\n\nSelect a module to view its commands."
    rows = _rows([_button(_title(key), f"hp:mod:{key}:0") for key in mods])
    rows.append([_button("Back", "hp:home"), _button("Close", "hp:close")])
    return text, _markup(rows)


def _category_for(module):
    return next((key for key, (_, modules) in CATEGORIES.items() if module in modules), "more")


def module_menu(help_map, module, page=0):
    commands = list(help_map.get(module, {}).items())
    if not commands:
        return home(help_map)
    last = max(0, ceil(len(commands) / PAGE_SIZE) - 1)
    page = min(max(0, page), last)
    offset = page * PAGE_SIZE
    visible = commands[offset:offset + PAGE_SIZE]
    rows = _rows([_button(_label(cmd), f"hp:cmd:{module}:{idx}", command=True) for idx, (cmd, _) in enumerate(visible, offset)])
    if last:
        nav = []
        if page > 0:
            nav.append(_button("Previous", f"hp:mod:{module}:{page - 1}"))
        nav.append(_button(f"{page + 1}/{last + 1}", "hp:noop"))
        if page < last:
            nav.append(_button("Next", f"hp:mod:{module}:{page + 1}"))
        rows.append(nav)
    category = _category_for(module)
    target = f"hp:cat:{category}" if len(_modules(help_map, category)) > 1 else "hp:home"
    rows.append([_button("Back", target), _button("Home", "hp:home")])
    text = f"<b>{escape(_title(module))}</b>\n\n{len(commands)} commands. Tap a command for its usage."
    return text, _markup(rows)


def command_menu(help_map, module, index):
    commands = list(help_map.get(module, {}).items())
    if index < 0 or index >= len(commands):
        return module_menu(help_map, module)
    command, description = commands[index]
    syntax = escape(_format(command))
    text = (
        f"<b>{escape(_title(module))} • Command</b>\n\n"
        f"<b>Usage:</b> <code>{syntax}</code>\n\n"
        f"{_description(description)}\n\n"
        "Copy or type the command from your own connected account. "
        "Replace placeholders or reply to a message when required."
    )
    return text, _markup([[
        _button("Commands", f"hp:mod:{module}:{index // PAGE_SIZE}"),
        _button("Home", "hp:home"),
    ]])


def render_menu(help_map, action):
    """Resolve a navigation key; never executes a userbot command."""
    if action == "hp:home":
        return home(help_map)
    if action == "hp:guide":
        return (
            "<b>HOW TO USE ISTKHAR USERBOT</b>\n\n"
            "1. Connect your own account through your private hosting configuration.\n"
            "2. Open Help &amp; Commands and select a category, module and command.\n"
            "3. Copy the exact command and use it from your connected Telegram account.\n"
            "Never share your login code or session string in chat.",
            _markup([[_button("Back", "hp:home"), _button("Setup", "hp:setup")]]),
        )
    if action == "hp:setup":
        return (
            "<b>USERBOT SETUP</b>\n\n"
            "Configure your own API_ID, API_HASH, BOT_TOKEN, OWNER_ID and STRING_SESSION1 "
            "in your hosting environment. Restart your deployment after saving them. "
            "Never send your session, login code or token to this bot.",
            _markup([[_button("Back", "hp:guide"), menu_button(
                "Deployment guide", url="https://github.com/TEAM-ISTKHAR/ISTKHAR_USERBOT#-deployment"
            )]]),
        )
    if action == "hp:close":
        return "<b>Help menu closed.</b>", _markup([[_button("Reopen Help", "hp:home")]])
    parts = action.split(":")
    if len(parts) == 3 and parts[:2] == ["hp", "cat"]:
        return category_menu(help_map, parts[2])
    if len(parts) == 4 and parts[0] == "hp" and parts[1] in {"mod", "cmd"}:
        try:
            number = int(parts[3])
        except ValueError:
            return home(help_map)
        if parts[2] not in help_map:
            return home(help_map)
        return module_menu(help_map, parts[2], number) if parts[1] == "mod" else command_menu(help_map, parts[2], number)
    return home(help_map)


def help_action(help_map, arg):
    """Resolve .help [module/category] without relying on a fixed index."""
    arg = arg.strip().lower()
    for module in help_map:
        if module.lower() == arg:
            return f"hp:mod:{module}:0"
    if arg in CATEGORIES or arg == "more":
        return f"hp:cat:{arg}"
    return "hp:home"

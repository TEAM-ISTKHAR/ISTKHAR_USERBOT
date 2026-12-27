"""Offline smoke tests. No Telegram or MongoDB connection is opened."""
import asyncio
import importlib
import os
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import patch, AsyncMock

os.environ.update(
    API_ID="12345",
    API_HASH="a" * 32,
    OWNER_ID="123456",
    BOT_TOKEN="123456:dummy",
    STRING_SESSION1="dummy-local-test",
    MONGO_URL="mongodb://localhost:27017",
    SUDO_USERS="",
    **{f"STRING_SESSION{i}": "" for i in range(2, 11)},
)

from ISTKHAR import CMD_HELP, app, clients
from ISTKHAR.personal_plugins import PERSONAL_PLUGINS, DATABASE_PLUGINS, clean_help
from ISTKHAR.helper.inline import paginate_help
from server import app as health_app, ready
from config import validate


class PersonalTests(unittest.TestCase):
    def test_config(self):
        validate()

    def test_plugins_import_and_register(self):
        for spec in PERSONAL_PLUGINS + DATABASE_PLUGINS:
            module, *handlers = spec.split()
            with self.subTest(module=module):
                imported = importlib.import_module("ISTKHAR.plugins." + module)
                for handler in handlers:
                    self.assertTrue(getattr(imported, handler).handlers)
        registered = []
        client = clients[0]
        with patch.object(client, "add_handler", side_effect=lambda handler, group=0: registered.append(handler)):
            client.load_plugins()
        self.assertGreater(len(registered), 40)
        self.assertFalse(any(".plugins.spam." in m or ".plugins.cctools." in m for m in sys.modules))
        clean_help(CMD_HELP)
        self.assertNotIn(".everyone `or` .mentionall", CMD_HELP.get("tag", {}))
        self.assertNotIn("inviteall @username", CMD_HELP.get("invite", {}))

    def test_help_layout(self):
        for n in (0, 1, 2, 3, 4, 5, 15):
            modules = {f"m{i}": {} for i in range(n)}
            rows = paginate_help(0, modules, "test")
            found = [button.text for row in rows for button in row]
            self.assertEqual(set(found), set(modules))
        pages = paginate_help(1, {f"m{i}": {} for i in range(16)}, "test")
        self.assertTrue(any(button.callback_data.startswith("test_prev") for row in pages for button in row))

    def test_health(self):
        with health_app.test_client() as client:
            ready.clear()
            self.assertEqual(client.get("/health").status_code, 503)
            ready.set()
            self.assertEqual(client.get("/").status_code, 200)
            ready.clear()

    def test_translation_arguments(self):
        from ISTKHAR.plugins.basic.translate import translation_arguments
        self.assertEqual(translation_arguments(SimpleNamespace(command=["tr", "hi", "Hello", "world"], reply_to_message=None)), ("hi", "google", "Hello world"))
        self.assertEqual(translation_arguments(SimpleNamespace(command=["tr", "hi"], reply_to_message=SimpleNamespace(text=None, caption="Caption"))), ("hi", "google", "Caption"))
        self.assertIsNone(translation_arguments(SimpleNamespace(command=["tr"], reply_to_message=None)))


    def test_clickable_help_navigation(self):
        from ISTKHAR.helper.help_menu import home, render_menu
        sample = {
            "profile": {"setname": "Set your name"},
            "translate": {".tr": "Translate <text>"},
            "text": {f".test{i}": f"Description {i}" for i in range(12)},
        }
        text, home_markup = home(sample)
        self.assertIn("Available Modules", text)
        buttons = [b for row in home_markup.inline_keyboard for b in row]
        self.assertIn("hp:cat:profile", [b.callback_data for b in buttons])
        text, markup = render_menu(sample, "hp:cat:profile")
        self.assertIn("1 commands", text)
        self.assertEqual(markup.inline_keyboard[0][0].callback_data, "hp:cmd:profile:0")
        text, markup = render_menu(sample, "hp:cmd:translate:0")
        self.assertIn("<code>.tr</code>", text)
        self.assertIn("&lt;text&gt;", text)
        text, markup = render_menu(sample, "hp:mod:text:1")
        callbacks = [b.callback_data for row in markup.inline_keyboard for b in row]
        self.assertIn("hp:cmd:text:11", callbacks)
        self.assertNotIn("hp:cmd:text:0", callbacks)
        self.assertTrue(all(len(cb.encode()) <= 64 for cb in callbacks))
        text, markup = render_menu(sample, "hp:cmd:text:99999")
        self.assertIn("12 commands", text)
        text, _ = render_menu(sample, "hp:cat:pm")
        self.assertIn("MONGO_URL", text)
        text, _ = render_menu(sample, "hp:close")
        self.assertIn("closed", text)

    def test_styled_help_buttons(self):
        from ISTKHAR.helper.button_style import bold_label, colored_markup
        from ISTKHAR.helper.help_menu import CATEGORIES, home, render_menu
        sample = {modules[0]: {"demo": "Example"} for _, modules in CATEGORIES.values()}
        _, markup = home(sample)
        rows = colored_markup(markup)["inline_keyboard"]
        self.assertEqual([len(row) for row in rows], [3, 3, 3, 2])
        self.assertEqual(rows[0][0]["text"], bold_label("Profile"))
        self.assertEqual(rows[0][0]["style"], "success")
        self.assertEqual(rows[-1][-1]["style"], "danger")
        self.assertTrue(all(0 < len(button["callback_data"].encode()) <= 64
                            for row in rows for button in row))
        _, markup = render_menu(sample, "hp:guide")
        self.assertEqual(markup.inline_keyboard[0][1].callback_data, "hp:setup")
        _, markup = render_menu(sample, "hp:setup")
        setup = colored_markup(markup)["inline_keyboard"]
        self.assertTrue(setup[0][1]["url"].endswith("#-deployment"))
        _, markup = render_menu(sample, "hp:mod:profile:0")
        self.assertEqual(markup.inline_keyboard[0][0].text, ".demo")

    def test_visitor_callback_is_read_only(self):
        from ISTKHAR.plugins.bot.bot import help_panel_callback
        visitor = SimpleNamespace(
            data="hp:home", inline_message_id="dummy-inline-id",
            message=None, from_user=SimpleNamespace(id=987654),
            answer=AsyncMock(),
        )
        fake_client = SimpleNamespace(edit_inline_text=AsyncMock())
        # Pyrogram's callback interacts only with the UI, not a personal account.
        asyncio.get_event_loop().run_until_complete(help_panel_callback(fake_client, visitor))
        fake_client.edit_inline_text.assert_awaited_once()
        visitor.answer.assert_awaited_once()

    def test_all_registered_help_modules_are_reachable(self):
        from ISTKHAR.helper.help_menu import CATEGORIES, home, render_menu, _category_for
        for spec in PERSONAL_PLUGINS + DATABASE_PLUGINS:
            importlib.import_module("ISTKHAR.plugins." + spec.split()[0])
        clean_help(CMD_HELP)
        for module, commands in CMD_HELP.items():
            if not commands:
                continue
            with self.subTest(module=module):
                text, markup = render_menu(CMD_HELP, f"hp:mod:{module}:0")
                for row in markup.inline_keyboard:
                    for button in row:
                        self.assertLessEqual(len(button.callback_data.encode()), 64)
                for i in range(len(commands)):
                    text, markup = render_menu(CMD_HELP, f"hp:cmd:{module}:{i}")
                    self.assertIn("<b>Usage:</b>", text)
                    self.assertIn("hp:home", [b.callback_data for row in markup.inline_keyboard for b in row])

    def test_companion_imports(self):
        # Register UI handlers without connecting. Their registration tasks are local.
        for module in ("start", "inline", "bot"):
            importlib.import_module("ISTKHAR.plugins.bot." + module)


if __name__ == "__main__":
    unittest.main()

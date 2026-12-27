"""Offline smoke tests. No Telegram or MongoDB connection is opened."""
import asyncio
import importlib
import os
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import patch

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

    def test_companion_imports(self):
        # Register UI handlers without connecting. Their registration tasks are local.
        for module in ("start", "inline", "bot"):
            importlib.import_module("ISTKHAR.plugins.bot." + module)


if __name__ == "__main__":
    unittest.main()

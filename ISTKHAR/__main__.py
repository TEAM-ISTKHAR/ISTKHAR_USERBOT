import asyncio
import logging
import threading

from pyrogram import idle
from config import validate
from ISTKHAR import app, clients, ids, CMD_HELP
from ISTKHAR.personal_plugins import clean_help
from server import make_health_server, ready

log = logging.getLogger("ISTKHAR")


async def start_bot():
    started = []
    try:
        # Import only the companion UI, before starting the bot.
        from ISTKHAR.plugins.bot import start, inline, bot  # noqa: F401
        await app.start()
        started.append(app)
        log.info("Companion bot connected.")
        for cli in clients:
            try:
                await cli.start()
                started.append(cli)
                me = await cli.get_me()
                ids.append(me.id)
                log.info("Personal client %s connected.", cli.name)
            except Exception as exc:
                log.error("Personal client %s failed: %s", cli.name, type(exc).__name__)
                if cli.is_connected and cli not in started:
                    try:
                        await cli.disconnect()
                    except Exception:
                        pass
        if not ids:
            raise RuntimeError("No personal session could connect. Check API credentials and session validity.")
        clean_help(CMD_HELP)
        ready.set()
        log.info("Userbot ready (%s personal clients).", len(ids))
        await idle()
    finally:
        ready.clear()
        for cli in reversed(started):
            try:
                await cli.stop()
            except Exception as exc:
                log.warning("Could not stop %s: %s", cli.name, type(exc).__name__)
        ids.clear()


def main():
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
    try:
        validate()
    except ValueError as exc:
        log.error("%s", exc)
        return 1
    server = make_health_server()
    thread = threading.Thread(target=server.serve_forever, name="health-server", daemon=True)
    thread.start()
    try:
        # Pyrogram clients were created on this loop; avoid switching loops.
        asyncio.get_event_loop().run_until_complete(start_bot())
    except KeyboardInterrupt:
        pass
    except Exception as exc:
        log.error("Startup failed: %s", type(exc).__name__)
        if isinstance(exc, RuntimeError):
            log.error("%s", exc)
        return 1
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

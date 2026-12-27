<div align="center">

<img src="cache/readme-banner.svg" width="100%" alt="ISTKHAR USERBOT — personal Telegram utilities">

<br/>

[![Python](https://img.shields.io/badge/Python-3.12-22d3ee?style=for-the-badge&logo=python&logoColor=white&labelColor=0f172a)](https://www.python.org/)
[![Pyrogram](https://img.shields.io/badge/Pyrogram-2.0.106-8b5cf6?style=for-the-badge&logo=telegram&logoColor=white&labelColor=0f172a)](https://docs.pyrogram.org/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ed?style=for-the-badge&logo=docker&logoColor=white&labelColor=0f172a)](Dockerfile)

[![Stars](https://img.shields.io/github/stars/TEAM-ISTKHAR/ISTKHAR_USERBOT?style=flat-square&color=22d3ee)](https://github.com/TEAM-ISTKHAR/ISTKHAR_USERBOT/stargazers)
[![Forks](https://img.shields.io/github/forks/TEAM-ISTKHAR/ISTKHAR_USERBOT?style=flat-square&color=a78bfa)](https://github.com/TEAM-ISTKHAR/ISTKHAR_USERBOT/forks)
[![Watchers](https://img.shields.io/github/watchers/TEAM-ISTKHAR/ISTKHAR_USERBOT?style=flat-square&color=38bdf8)](https://github.com/TEAM-ISTKHAR/ISTKHAR_USERBOT/watchers)
[![Last commit](https://img.shields.io/github/last-commit/TEAM-ISTKHAR/ISTKHAR_USERBOT?style=flat-square&color=34d399)](https://github.com/TEAM-ISTKHAR/ISTKHAR_USERBOT/commits/main)
[![License](https://img.shields.io/github/license/TEAM-ISTKHAR/ISTKHAR_USERBOT?style=flat-square&color=fbbf24)](LICENSE)

**Your Telegram account. Your personal toolkit.**

Interactive command menus, everyday utilities and flexible deployment options.

[Features](#-features) · [Deployment](#-deployment) · [Variables](#-configuration) · [Commands](#-interactive-help) · [Support](#-support--credits)

</div>

---

## ✦ Features

| Module | What you can do |
|:---|:---|
| 👤 **Profile** | Manage your own name, bio and profile photo. |
| 🌙 **AFK** | Set an away status and manage personal replies. |
| 🖼 **Stickers** | Create and manage stickers, quotes and meme-style images. |
| 🌐 **Translate** | Translate a message and look up words. |
| 💬 **Chat tools** | Use permission-aware chat controls and message utilities. |
| 🛡 **PM Guard** | Optional MongoDB-backed personal-message protection. |
| ⚡ **Status** | Check ping, uptime and userbot information. |
| 🎨 **Fun & utilities** | Animations, weather, search, uploads and text effects. |

> Original plugin source files remain in the repository. The personal-use runtime activates only its reviewed plugin inventory; spam, raid, card scraping, bulk-impact automation and other unreviewed legacy modules are not enabled.

## 🚀 Deployment

<div align="center">

**RAILWAY · RECOMMENDED FOR THIS PROJECT**

[![Deploy on Railway](https://img.shields.io/badge/Deploy%20on%20Railway-000000?style=for-the-badge&logo=railway&logoColor=white)](https://railway.com/new)

[![Deploy on Heroku](https://img.shields.io/badge/Deploy%20on%20Heroku-430098?style=for-the-badge&logo=heroku&logoColor=white)](https://dashboard.heroku.com/new?template=https://github.com/TEAM-ISTKHAR/ISTKHAR_USERBOT)
[![Deploy on Render](https://img.shields.io/badge/Deploy%20on%20Render-46E3B7?style=for-the-badge&logo=render&logoColor=black)](https://render.com/deploy?repo=https://github.com/TEAM-ISTKHAR/ISTKHAR_USERBOT)
[![Deploy on VPS](https://img.shields.io/badge/Deploy%20on%20VPS-f97316?style=for-the-badge&logo=ubuntu&logoColor=white)](#vps-installation)

</div>

### Railway installation

1. Open [Railway New Project](https://railway.com/new) → **Deploy from GitHub repo**.
2. Choose **TEAM-ISTKHAR/ISTKHAR_USERBOT** → branch `main`.
3. Open the service's **Variables** tab and enter your values (see below).
4. Deploy using the root **Dockerfile**. Set **Healthcheck Path** to `/health`; use one replica.
5. Check the logs for **Userbot ready**.

The Dockerfile's start command is:

```bash
bash start.sh
```

Already hosting this bot on Railway? Keep the existing service and variables, connect the main branch, and redeploy the latest commit. The Railway button opens the new-project screen; repository selection is still required.

<details>
<summary><b>Railway settings & troubleshooting</b></summary>

| Setting | Value |
|:---|:---|
| Source | TEAM-ISTKHAR/ISTKHAR_USERBOT · main |
| Root directory | Repository root |
| Builder | Dockerfile |
| Start command | `bash start.sh` |
| Healthcheck path | `/health` |
| Healthcheck timeout | 300 seconds |
| Replicas | 1 |

Railway supplies the port automatically; leave `PORT` unset in Railway unless you deliberately configure a target port. A public service domain is not required for Telegram connectivity.

- If deployment fails, inspect the deployment logs and confirm your private variables are set.
- Use only one service for a given personal session.
- If inline help is unavailable, enable the companion bot's inline mode in BotFather or open its private `/help` menu.
- PM Guard requires a reachable and authorized MongoDB connection.
- If your existing service has a legacy builder or start-command override, use the root Dockerfile configuration instead.

For the normal dashboard workflow, no additional Railway config file is needed.

[Railway Dockerfile guide](https://docs.railway.com/builds/dockerfiles) · [Service variables](https://docs.railway.com/variables/reference)

</details>

### Heroku installation

Use the Heroku button above, fill in the required config vars and deploy the container. Enable the worker process if it is not already active.

### Render installation

Use the Render button above, fill in the variables, select the Docker-based service and deploy. A hosting plan must support a continuously running process.

### VPS installation

Ubuntu/Debian — Python 3.11 or 3.12 recommended.

**1 · Install system requirements**

```bash
sudo apt-get update
sudo apt-get install -y git python3 python3-venv python3-dev build-essential ffmpeg libmediainfo0v5 libcairo2
```

**2 · Clone the official repository**

```bash
git clone https://github.com/TEAM-ISTKHAR/ISTKHAR_USERBOT.git
cd ISTKHAR_USERBOT
```

**3 · Set up the virtual environment**

```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

**4 · Configure and start**

```bash
cp -n sample.env local.env
nano local.env
```

```bash
bash start.sh
```

<details>
<summary><b>Update an existing VPS installation</b></summary>

Stop the previous userbot process first. From the existing project folder:

```bash
git pull --ff-only origin main
source venv/bin/activate
pip install -r requirements.txt
bash start.sh
```

Your private `local.env` and virtual environment are not replaced by these commands.

</details>

## 🔐 Configuration

Copy the following names into your host's private environment-variable settings, or edit `local.env` on your VPS. Fill in your own values.

```dotenv
API_ID=
API_HASH=
OWNER_ID=
BOT_TOKEN=
STRING_SESSION1=
```

| Variable | Purpose | Required |
|:---|:---|:---:|
| `API_ID` | Your Telegram API ID from [my.telegram.org](https://my.telegram.org/) | ✓ |
| `API_HASH` | Your Telegram API hash | ✓ |
| `OWNER_ID` | Your numeric Telegram user ID | ✓ |
| `BOT_TOKEN` | Companion bot token from [BotFather](https://t.me/BotFather) | ✓ |
| `STRING_SESSION1` | Your own Pyrogram personal session | ✓* |
| `MONGO_URL` | MongoDB connection for PM Guard | Optional |
| `ALIVE_PIC` | Alive message image URL | Optional |
| `ALIVE_TEXT` | Customize your alive message | Optional |
| `SUDO_USERS` | Explicit trusted user IDs, if needed | Optional |
| `LOG_GROUP`, `PM_LOGGER` | Optional configured logging destinations | Optional |

\* At least one personal `STRING_SESSION1` through `STRING_SESSION10` must be supplied. Use only accounts you own or are authorized to operate.

See [sample.env](sample.env) for all supported variable names. Never share session strings, bot tokens or database credentials in chat or commit them to GitHub. Rotate any live secrets that were previously exposed.

## 📚 Interactive Help

Use `.help`, `.helpme`, `.plugins` or `.modules` from your connected personal account.

<div align="center">

**╭─── ɪsᴛᴋʜᴀʀ ᴜsᴇʀʙᴏᴛ ───╮**
**Available Modules · Prefix `.`**

| | |
|:---:|:---:|
| 👤 Profile | 🌙 AFK |
| 🖼 Stickers | 🌐 Translate |
| 💬 Chat Tools | 🛡 PM Guard |
| ⚡ Status | 🎨 Fun |
| 🛠 Utilities | ✖ Close |

<sub>Illustrative menu layout — not a live screenshot.</sub>

</div>

Tap a category → choose a module → tap a command to read its usage. Back, Home and pagination keep navigation simple. The companion bot also includes a **Help & Commands** button on `/start` and a private-chat `/help` command.

Visitors can browse the read-only help; command buttons do not grant control of your personal account. To open inline menus from the userbot, enable inline mode for your companion bot in BotFather.

### Quick commands

| Command | Description |
|:---|:---|
| `.ping` | Check response latency. |
| `.alive` | View bot status. |
| `.uptime` | See running time. |
| `.help` | Open the command menu. |
| `.afk` | Enable away mode. |
| `.tr hi Hello` | Translate text into Hindi. |
| `.stats` | Check personal account chat statistics. |

Some utilities rely on external services and may change independently of the bot.

## 🧩 Health check & local validation

The application reads the hosting platform's `PORT` (default 8080). The `/health` endpoint returns HTTP 200 after a personal Telegram session connects. During startup it returns HTTP 503.

Run the offline checks after installing dependencies:

```bash
python -m unittest discover -s ISTKHAR/tests -v
```

These tests use dummy settings and do not connect to Telegram or MongoDB.

## 🤝 Support & Credits

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-TEAM--ISTKHAR-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/TEAM-ISTKHAR)
[![Support](https://img.shields.io/badge/Telegram-Support-229ED9?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/PURVI_SUPPORT)
[![Report issue](https://img.shields.io/badge/Report-an%20issue-64748b?style=for-the-badge&logo=github&logoColor=white)](https://github.com/TEAM-ISTKHAR/ISTKHAR_USERBOT/issues)

**Special thanks:** [Team Istkhar / MUSARRAT](https://github.com/TEAM-ISTKHAR/MUSARRAT) & existing plugin contributors.

Originally branded **THUNDER X USERBOT**. See [LICENSE](LICENSE) for the project's license.

**Made with ❤️ by TEAM ISTKHAR**

</div>

# 𝗧𝗛𝗨𝗡𝗗𝗘𝗥X𝗨𝗦𝗘𝗥𝗕𝗢𝗧

<p align="center">⚡️𝗔 𝗣𝗢𝗪𝗘𝗥𝗙𝗨𝗟 𝗜𝗗 𝗨𝗦𝗘𝗥𝗕𝗢𝗧⚡️</p>

<h1 align="center"
### 🇮🇳🇮🇳 𝗔𝗟𝗟𝗔𝗛 𝗛𝗨 𝗔𝗞𝗕𝗔𝗥 🇮🇳🇮🇳
<h1 align="center"
  
<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif">
<img src="https://readme-typing-svg.herokuapp.com?color=FF0085&width=620&lines=🍁+🇮🇳+𝗣𝗢𝗪𝗘𝗥𝗘𝗗+𝗕𝗬+𝗜𝗦𝗧𝗞𝗛𝗔𝗥+𝗞𝗜𝗡𝗚+𝗕𝗜𝗛𝗔𝗥+🇮🇳+🍁"></b></h3>
<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif">
<h1 align="center"><b>𝐓ᴇᴀᴍ 𝐈sᴛᴋʜᴀʀ 𝐁ᴏᴛs</b></h1>
<p align="center"><a href="https://ll_THUNDER_lll"><img src="https://files.catbox.moe/4ij9ru.jpg" width="400"></a></p>
<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif">


<h3 align="center">
    ─「 ᴅᴇᴩʟᴏʏ ᴏɴ ʜᴇʀᴏᴋᴜ / ʀᴇɴᴅᴇʀ 」─
</h3>

<p align="center"><a href="https://dashboard.heroku.com/new?template=https://github.com/TEAM-ISTKHAR/ISTKHAR_USERBOT"> <img src="https://img.shields.io/badge/Deploy%20On%20Heroku-green?style=for-the-badge&logo=heroku" width="220" height="38.45"/></a></p>




## 𝖣𝖤𝖯𝖫𝖮𝖸 𝖳𝖮 𝖱𝖤𝖭𝖣𝖤𝖱

[![DEPLOY TO RENDER](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/TEAM-ISTKHAR/ISTKHAR_USERBOT)

## String Session

Create a Pyrogram session for your own Telegram account locally. Do not send session strings to a Telegram bot or public chat.


![Readme Card](https://github-readme-stats.vercel.app/api/pin/?username=TEAM-ISTKHAR&repo=ISTKHAR_USERBOT&theme=flag-india)


<h3 align="center">
    ─「 sᴜᴩᴩᴏʀᴛ 」─
</h3>

<p align="center">
<a href="https://t.me/PURVI_SUPPORT"><img src="https://img.shields.io/badge/-Support%20Group-blue.svg?style=for-the-badge&logo=Telegram"></a>
</p>

<p align="center">
<a href="(https://t.me/https://t.me/+Q25anL0Ckuk5NzM1"><img src="https://img.shields.io/badge/-Support%20Channel-blue.svg?style=for-the-badge&logo=Telegram"></a>
</p>


- <b> sᴩᴇᴄɪᴀʟ ᴛʜᴀɴᴋs ᴛᴏ [𝖳HE ISTKHAR MUSIC™](https://github.com/TEAM-ISTKHAR) ғᴏʀ [𝖳HE ISTKHAR MUSIC™](https://github.com/TEAM-ISTKHAR/MUSARRAT) </b>

## Personal-use update

The original plugin source files remain in the repository. The runtime now
loads a reviewed set of personal utilities rather than recursively starting
every legacy plugin. Mass messaging/raid actions, card-data scraping, bulk
account or group actions, and other high-risk automation are not activated.
The companion bot never accepts session strings through a chat.

### VPS (Python 3.11 or 3.12)

```bash
git clone https://github.com/TEAM-ISTKHAR/ISTKHAR_USERBOT.git
cd ISTKHAR_USERBOT
sudo apt-get update
sudo apt-get install -y python3-venv python3-dev build-essential ffmpeg libmediainfo0v5 libcairo2
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
cp sample.env local.env
nano local.env
bash start.sh
```

Fill your own `API_ID`, `API_HASH`, `OWNER_ID`, `BOT_TOKEN` and
`STRING_SESSION1` in the private environment file or hosting dashboard.
`MONGO_URL` is optional; it enables MongoDB-backed PM Guard when supplied.
Existing secondary session environment variables remain supported for your own
accounts. Do not send or publish session strings. Rotate any live secrets that
were ever committed to Git.

### Heroku / Render

Use the existing repository deploy button and fill the environment variables
above. Container startup now uses a single health server, reading the hosting
platform's `PORT` (default 8080); `/health` returns HTTP 200 once at least one
personal Telegram session connects.

### Personal utilities

Use `.help` / `.modules` to see the available commands, including `.ping`,
`.alive`, `.uptime`, account profile controls, AFK, stickers, translation,
and permission-aware chat tools. Some external services can change or become
unavailable independently of the bot.

### Clickable help panel

Use `.help`, `.helpme`, `.plugins` or `.modules` from your connected
personal account. The companion bot also has a `/help` command and a
**Help & Commands** button on /start. Select a category, a module and a
command; use Back, Home and pagination to browse. Visitors can read the help
without being given access to your Telegram account. Command buttons display
the syntax rather than executing account actions on behalf of a visitor.
For inline help, enable inline mode for your companion bot in BotFather.

# Railway deployment

## Recommended: deploy from GitHub

1. Open [Railway](https://railway.com/new) and choose **Deploy from GitHub repo** (or connect a repository from an existing service).
2. Select **TEAM-ISTKHAR/ISTKHAR_USERBOT**, branch **main**. Allow the Railway GitHub integration access to that repository if needed.
3. In the service **Variables** tab, add the five required values from your own Telegram account and BotFather. Add the optional variables only when you need them.

   ```dotenv
   API_ID=
   API_HASH=
   OWNER_ID=
   BOT_TOKEN=
   STRING_SESSION1=
   MONGO_URL=
   ```

   Leave out `MONGO_URL` if you do not need PM Guard. Never commit or share actual session strings or tokens. For a complete list of names, see [sample.env](../sample.env).

4. In service settings, use the repository root and the Dockerfile builder. Railway automatically detects the capitalized [Dockerfile](../Dockerfile). Its default command runs `bash start.sh`; remove any conflicting custom start command, or set it to the same command.
5. Set the health-check path to `/health`, using a timeout of 300 seconds if needed. Leave `PORT` to Railway; the health server uses the supplied value.
6. Use a single service replica. Deploy and inspect the deployment logs for **Userbot ready**.
7. Enable inline mode through your companion bot's BotFather settings if you want `.help` to open the inline menu. The companion bot's private `/help` menu works independently of inline mode.

The service can communicate with Telegram over its outbound network connection; it does not need a public domain to function as a Telegram userbot.

## Existing Railway service

Keep using the same service and private variables. Check that it is connected to the `main` branch of the repository, then redeploy the latest commit if necessary. Do not create a second service using the same personal session string.

If an older service uses a custom builder, old start command, or a deprecated `railway.toml` / `railway.json` configuration, clear that override and use the root Dockerfile settings above.

## Optional infrastructure-as-code example

[.railway/railway.ts.example](../.railway/railway.ts.example) shows the newer Railway IaC format for a **new, dedicated project**, with its secrets unmanaged by IaC. It is intentionally an example rather than an automatically applied configuration. The existing service/dashboard workflow does not need it.

If you choose the IaC workflow, consult the [official guide](https://docs.railway.com/infrastructure-as-code), ensure the linked project and service name match your intended resources, and review the plan before applying any change. Do not apply the example to an existing shared project; it declares only a single service.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Build does not use Python 3.12 | Ensure the root Dockerfile is detected and there is no custom builder override. |
| Missing required setting | Check the five required Variables are present and nonempty. |
| Session does not connect | Check the API credentials and that the personal session is valid. Keep only one instance of that session running. |
| Health check fails | Confirm the process logs, `/health`, and the platform-provided `PORT`. |
| Inline help is unavailable | Enable the companion bot's inline mode in BotFather, or use the private `/help` command. |
| PM Guard is not available | Supply a reachable, authorized MongoDB connection in `MONGO_URL`. |

Reference: [Dockerfiles](https://docs.railway.com/builds/dockerfiles) · [GitHub services](https://docs.railway.com/services) · [Railway variables](https://docs.railway.com/variables/reference).

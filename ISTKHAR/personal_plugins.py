"""Explicit personal-use plugin inventory.

Original plugin files are kept in Git. Do not recursively import the entire
legacy tree: unrelated high-risk automation should not run on personal accounts.
"""

PERSONAL_PLUGINS = [
    "basic.administrator",
    "basic.adminlist adminlist get_list_bots",
    "basic.afk",
    "basic.animation hearts wink hug pat pikachu adadino zeyenk helikopter",
    "basic.autoscroll",
    "basic.carbon",
    "basic.create",
    "basic.define",
    "basic.git_commands",
    "basic.google",
    "basic.invite invite_link",
    "basic.joinleave join leave",
    "basic.locks",
    "basic.mention mention_user",
    "basic.metrics",
    "basic.misc",
    "basic.nekobin",
    "basic.pats",
    "basic.ping",
    "basic.profile",
    "basic.purge",
    "basic.quote",
    "basic.stats",
    "basic.stickers",
    "basic.translate",
    "basic.ud",
    "basic.unsplash",
    "basic.upload_files",
    "basic.vctools",
    "basic.weather",
    "basic.whois",
    "fun.autopic",
    "fun.emoji",
    "fun.stickers",
    "fun.text_api",
    "fun.texts lorem nice reverse ok sad_cri send_oof pay_respects pay_respects_new calligraphic_f uwu_command weebify vapor stretch heads_tails text_reverse shrug table_flip flip_text",
    "help.help",
    "sudo.sudos gbanlist",
]

DATABASE_PLUGINS = ["private.pmguard", "private.apmguarde"]


def personal_plugins(database_enabled=False):
    return {
        "root": "ISTKHAR.plugins",
        "include": PERSONAL_PLUGINS + (DATABASE_PLUGINS if database_enabled else []),
    }


def clean_help(help_map):
    """Keep help menus consistent with the explicitly registered handlers."""
    help_map.pop("restart", None)
    lists = {
        "tag": {".admins", ".botlist"},
        "animation": {"dino", "sayang or lover", "helicopter", "hug", "wink", "love", "loveyou", "pat", "pikachu"},
        "invite": {"invitelink"},
        "joinleave": {"join [Username]", "leave [Username]"},
        "mention": {".mention"},
        "sudos": {"sudolist"},
        "text": {".compliment", ".devexcuse", ".insult", ".kanye", ".programmer",
                 ".affirmation", ".nice", ".reverse", ".vapor", ".weeb `or` .weebify",
                 ".ok", "-_-", ".f", ".F", "#f", "oof",
                 ";_; `or` .sad `or` cri", ".ht", ".reverset", ".shrug", ".tableflip"},
    }
    for module, supported in lists.items():
        if module in help_map:
            help_map[module] = {key: value for key, value in help_map[module].items() if key in supported}

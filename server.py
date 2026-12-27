import os
import threading
from flask import Flask
from werkzeug.serving import make_server

app = Flask(__name__)
ready = threading.Event()


@app.get("/")
@app.get("/health")
def health():
    if ready.is_set():
        return "ISTKHAR Userbot is Up & Running!", 200
    return "ISTKHAR Userbot is starting or stopped.", 503


def make_health_server():
    return make_server("0.0.0.0", int(os.environ.get("PORT", "8080")), app)


if __name__ == "__main__":
    make_health_server().serve_forever()

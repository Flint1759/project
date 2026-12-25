"""Run this file with Python 3.10+ in Visual Studio, VS Code or a terminal."""

import sys
from pathlib import Path

sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parent
if sys.version_info < (3, 10):
    raise SystemExit(
        "Grove requires Python 3.10 or newer. Select Python 3.12 in your IDE."
    )
sys.path.insert(0, str(ROOT))

required = (
    "config.py",
    "runtime/packages.zip",
    "controllers",
    "models",
    "services",
    "views/home.html",
    "static/grove.css",
)
if any(not (ROOT / item).exists() for item in required):
    raise SystemExit(
        "Extract the entire Grove ZIP first. Open the folder with app.py, then run python app.py."
    )

sys.path.insert(0, str(ROOT / "runtime" / "packages.zip"))

from flask import Flask
from werkzeug.serving import make_server

from config import Config
from controllers.routes import web
from models.repository import Accounts
from services.events import create_events
from services.facade import fresh


def create_app(database=None):
    config = Config()
    app = Flask(
        __name__,
        root_path=str(ROOT),
        template_folder="views",
        static_folder="static",
        static_url_path="/grove-fresh-assets",
    )
    
    app.jinja_env.globals["grove_css"] = (ROOT / "static" / "grove.css").read_text(
        encoding="utf-8"
    )

    @app.after_request
    def prevent_stale_pages(response):
        if response.mimetype == "text/html":
            response.headers["Cache-Control"] = "no-store"
        return response

    app.config.update(
        SESSION_COOKIE_NAME="grove_delivery",
        SECRET_KEY=config.secret,
        SESSION_COOKIE_SAMESITE="Lax",
        MAX_CONTENT_LENGTH=6 * 1024 * 1024,
    )
    app.accounts = Accounts(database or config.database(), fresh)
    app.events = create_events()
    app.register_blueprint(web)
    return app


if __name__ == "__main__":
    config = Config()
    app = create_app()
   
    try:
        server = make_server(config.host, config.port, app, threaded=True)
    except (SystemExit, OSError):
        print("Trying a free local port instead.", flush=True)
        server = make_server(config.host, 0, app, threaded=True)

    url = f"http://{config.host}:{server.server_port}/"
    print("Running on", url, flush=True)
    print("Keep this terminal open. Press Ctrl+C to stop.", flush=True)
    if "--open" in sys.argv:
        import webbrowser

        webbrowser.open(url)
    with server:
        server.serve_forever()

import os

from flask import Flask
from dotenv import load_dotenv
from .extensions import db, migrate
from .config import config_by_name


def create_app(config_name: str | None = None) -> Flask:
    load_dotenv()

    app = Flask(__name__)

    config_name = config_name or os.getenv(
        "APP_ENV", "development"
    )

    if config_name not in config_by_name:
        raise ValueError(f"Invalid config name: {config_name}")

    app.config.from_object(config_by_name[config_name]())

    # Temporary environment verification
    print("CONFIG_NAME:", config_name)
    print("DB_URI:", app.config["SQLALCHEMY_DATABASE_URI"])
    print("JWT_SECRET set?:", bool(app.config.get("JWT_SECRET")))

    if not app.config["SQLALCHEMY_DATABASE_URI"]:
        raise RuntimeError("DATABASE_URL must be configured.")

    db.init_app(app)
    migrate.init_app(app, db)

    from .main import main_bp

    app.register_blueprint(main_bp)

    return app

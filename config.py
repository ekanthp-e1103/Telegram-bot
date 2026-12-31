import os

# Keep credentials here. Do not share this file.
API_ID = os.getenv("API_ID", "")
API_HASH = os.getenv("API_HASH", "")
BOT_TOKEN = os.getenv("BOT_TOKEN", "")
STRING_SESSION = os.getenv("STRING_SESSION", "")

OWNER_ID = 6554632455

DATABASE = "musicbot.sqlite3"
DOWNLOAD_DIR = "downloads"
MAX_QUEUE = 40
IDLE_TIMEOUT = 300

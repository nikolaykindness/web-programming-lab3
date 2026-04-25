import os
from dotenv import load_dotenv

load_dotenv()

# База данных
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")

DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# JWT настройки
JWT_ACCESS_SECRET = os.getenv("JWT_ACCESS_SECRET", "default_access_secret")
JWT_REFRESH_SECRET = os.getenv("JWT_REFRESH_SECRET", "default_refresh_secret")
JWT_ACCESS_EXPIRATION_MINUTES = int(os.getenv("JWT_ACCESS_EXPIRATION_MINUTES", "15"))
JWT_REFRESH_EXPIRATION_DAYS = int(os.getenv("JWT_REFRESH_EXPIRATION_DAYS", "7"))
ALGORITHM = "HS256"

# OAuth Яндекс
YANDEX_CLIENT_ID = os.getenv("YANDEX_CLIENT_ID", "")
YANDEX_CLIENT_SECRET = os.getenv("YANDEX_CLIENT_SECRET", "")
YANDEX_REDIRECT_URI = os.getenv("YANDEX_REDIRECT_URI", "")

# Отладочный вывод
print(f"DB_USER = {repr(DB_USER)}")
print(f"DB_PASSWORD = {repr(DB_PASSWORD)}")
print(f"DB_NAME = {repr(DB_NAME)}")
print(f"DB_HOST = {repr(DB_HOST)}")
print(f"DATABASE_URL length = {len(DATABASE_URL)}")
print(f"DATABASE_URL first 80 chars = {DATABASE_URL[:80]}")
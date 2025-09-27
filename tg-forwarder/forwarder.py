import os
import asyncio
from telethon import TelegramClient, events
from aiogram import Bot

# --- ДАННЫЕ ЧЕРЕЗ ПЕРЕМЕННЫЕ ОКРУЖЕНИЯ ---
api_id = int(os.getenv(API_ID))
api_hash = os.getenv("API_HASH")
BOT_TOKEN = os.getenv("BOT_TOKEN")
MY_USER_ID = int(os.getenv("MY_USER_ID"))
channel_username = os.getenv("CHANNEL_USERNAME", "example_channel")

# --- ИНИЦИАЛИЗАЦИЯ ---
client = TelegramClient("session_name", api_id, api_hash)
bot = Bot(token=BOT_TOKEN)


@client.on(events.NewMessage(chats=channel_username))
async def handler(event):
    """Пересылаем новые сообщения из канала в личку"""
    msg = event.message
    try:
        if msg.video_note:  # если это кружочек 🎥
            file_path = await msg.download_media()
            async with bot:
                await bot.send_video_note(MY_USER_ID, open(file_path, "rb"))
            os.remove(file_path)
        else:
            # пересылаем сообщение целиком (forward)
            await client.forward_messages(MY_USER_ID, msg)

        print(f"[OK] Сообщение переслано: {msg.id}")
    except Exception as e:
        print(f"[ERR] Ошибка пересылки: {e}")


async def main():
    await client.start()
    print("✅ Forwarder запущен. Жду новые посты...")
    await client.run_until_disconnected()


if name == "main":
    asyncio.run(main())

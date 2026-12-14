import asyncio
import a2s
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

TOKEN = "8827305745:AAFLEjmIHClVhyRV_BYQ_LOr084jU2OUMEk"
SERVER_IP = "46.174.50.120"
SERVER_PORT = 27015

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("online", "server", "status"))
async def check_server(message: types.Message):
    address = (SERVER_IP, SERVER_PORT)
    try:
        info = await a2s.ainfo(address, timeout=3.0)
        players = await a2s.aplayers(address, timeout=3.0)

        player_list = "\n".join(
            [f"• {p.name} ({p.score} фрагов)" for p in players if p.name]
        ) or "Сейчас никого нет"

        text = (
            f"🎮 <b>{info.server_name}</b>\n"
            f"🗺 Карта: <code>{info.map_name}</code>\n"
            f"👥 Онлайн: <b>{info.player_count}/{info.max_players}</b>\n"
            f"🔌 IP: <code>{SERVER_IP}:{SERVER_PORT}</code>\n\n"
            f"<b>Игроки на сервере:</b>\n{player_list}"
        )
    except Exception:
        text = "❌ Сервер сейчас недоступен или не отвечает на запросы."

    await message.reply(text, parse_mode="HTML")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
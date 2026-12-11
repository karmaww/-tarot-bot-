import os
import requests
import time
import random
from flask import Flask
import threading

TOKEN = os.environ.get("TELEGRAM_TOKEN")
BASE_URL = f"https://api.telegram.org/bot{TOKEN}/"

cards = {
    "Шут": "Новые начинания, спонтанность и вера в лучшее.",
    "Маг": "У тебя есть все инструменты для решения вопроса.",
    "Жрица": "Прислушайся к интуиции.",
    "Императрица": "Время заботы, изобилия и творчества.",
    "Император": "Пора взять ситуацию под контроль.",
    "Влюбленные": "Важный выбор.",
    "Колесница": "Двигайся вперед.",
    "Отшельник": "Время побыть в тишине.",
    "Звезда": "Надежда и вдохновение.",
    "Луна": "Тайны и скрытые страхи.",
    "Солнце": "Успех и радость.",
    "Мир": "Гармония и завершение."
}

# --- ОБМАНКА ДЛЯ RENDER (создаем пустой сайт) ---
web_app = Flask(__name__)
@web_app.route('/')
def home():
    return "Bot is running!"
def run_web():
    web_app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))
# ------------------------------------------------

def get_updates(offset=None):
    try:
        return requests.get(BASE_URL + "getUpdates", params={"timeout": 30, "offset": offset}, timeout=35).json()
    except Exception:
        return {}

def send_message(chat_id, text):
    requests.post(BASE_URL + "sendMessage", json={"chat_id": chat_id, "text": text})

# Запускаем сайт в фоне
threading.Thread(target=run_web).start()

print("Бот запущен...")
last_id = None

while True:
    data = get_updates(last_id)
    if data.get("ok"):
        for upd in data["result"]:
            last_id = upd["update_id"] + 1
            if "message" in upd and "text" in upd["message"]:
                chat_id = upd["message"]["chat"]["id"]
                text = upd["message"]["text"]
                if text == "/start":
                    send_message(chat_id, "Привет 🔮 Напиши /card чтобы вытянуть карту.")
                elif text == "/card":
                    name = random.choice(list(cards.keys()))
                    send_message(chat_id, f"🎴 Твоя карта: {name}\n\n{cards[name]}")
    time.sleep(1)

import os
import requests
import time
import random

TOKEN = os.environ.get("TELEGRAM_TOKEN")
BASE_URL = f"https://api.telegram.org/bot{TOKEN}/"

cards = {
    "Шут": "Новые начинания, спонтанность и вера в лучшее.",
    "Маг": "У тебя есть все инструменты для решения вопроса. Действуй!",
    "Жрица": "Прислушайся к интуиции. Ответ уже внутри тебя.",
    "Императрица": "Время заботы, изобилия и творчества.",
    "Император": "Пора взять ситуацию под контроль.",
    "Влюбленные": "Важный выбор, связанный с чувствами.",
    "Колесница": "Двигайся вперед, преодолевая препятствия.",
    "Отшельник": "Время побыть в тишине и разобраться в себе.",
    "Звезда": "Надежда, вдохновение и светлая полоса.",
    "Луна": "Тайны, иллюзии и скрытые страхи.",
    "Солнце": "Успех, радость и ясность.",
    "Мир": "Завершение цикла, гармония и достижение цели."
}

def get_updates(offset=None):
    url = BASE_URL + "getUpdates"
    params = {"timeout": 30, "offset": offset}
    try:
        return requests.get(url, params=params, timeout=35).json()
    except Exception:
        return {}

def send_message(chat_id, text):
    url = BASE_URL + "sendMessage"
    requests.post(url, json={"chat_id": chat_id, "text": text})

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
                    send_message(chat_id, "Привет 🔮 Я — Таро-Шёпот.\nНапиши /card чтобы вытянуть карту.")
                elif text == "/card":
                    name = random.choice(list(cards.keys()))
                    send_message(chat_id, f"🎴 Твоя карта: {name}\n\n{cards[name]}")
    time.sleep(1)

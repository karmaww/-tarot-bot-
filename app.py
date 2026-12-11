import os
import random
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Берем токен из настроек безопасности (переменных окружения)
TOKEN = os.environ.get("TELEGRAM_TOKEN")

# База карт и их значений (для примера)
cards = {
    "Шут": "Новые начинания, спонтанность и вера в лучшее.",
    "Маг": "У тебя есть все инструменты для решения вопроса. Действуй!",
    "Жрица": "Прислушайся к интуиции. Ответ уже внутри тебя.",
    "Императрица": "Время заботы, изобилия и творчества.",
    "Император": "Пора взять ситуацию под контроль и навести порядок.",
    "Влюбленные": "Важный выбор, связанный с чувствами или партнерством.",
    "Колесница": "Двигайся вперед, преодолевая препятствия.",
    "Отшельник": "Время побыть в тишине и разобраться в себе.",
    "Звезда": "Надежда, вдохновение и светлая полоса.",
    "Луна": "Тайны, иллюзии и скрытые страхи. Будь внимателен.",
    "Солнце": "Успех, радость и ясность.",
    "Мир": "Завершение цикла, гармония и достижение цели."
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет 🔮 Я — Таро-Шёпот.\n"
        "Напиши /card, чтобы вытянуть карту дня и получить подсказку."
    )

async def card(update: Update, context: ContextTypes.DEFAULT_TYPE):
    name = random.choice(list(cards.keys()))
    meaning = cards[name]
    await update.message.reply_text(f"🎴 Твоя карта: **{name}**\n\n{meaning}", parse_mode='Markdown')

if __name__ == '__main__':
    # Запускаем бота
    app = ApplicationBuilder().token(TOKEN).build()
    
    # Добавляем команды
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("card", card))
    
    # Бот начинает работу
    print("Бот запущен...")
    app.run_polling()

import os
import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, CallbackContext, CallbackQueryHandler

TOKEN = os.environ.get("TELEGRAM_TOKEN")
paid_users = set()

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

def start(update: Update, context: CallbackContext):
    update.message.reply_text("Привет 🔮 Я — Таро-Шёпот.\nНапиши /card, чтобы вытянуть карту.\nНапиши /buy для доступа к безлимиту.")

def card(update: Update, context: CallbackContext):
    user_id = update.effective_user.id
    name = random.choice(list(cards.keys()))
    meaning = cards[name]
    
    if user_id not in paid_users:
        update.message.reply_text(f"🎴 Твоя карта: **{name}**\n\n{meaning}\n\n💎 Хочешь безлимит? Нажми /buy.", parse_mode='Markdown')
    else:
        update.message.reply_text(f"🎴 Твоя карта: **{name}**\n\n{meaning}\n\n✨ Спасибо за подписку!", parse_mode='Markdown')

def buy(update: Update, context: CallbackContext):
    keyboard = [[InlineKeyboardButton("Купить безлимит (100 ⭐️)", callback_data="buy_premium")]]
    update.message.reply_text("💎 Безлимитный доступ:", reply_markup=InlineKeyboardMarkup(keyboard))

def button_handler(update: Update, context: CallbackContext):
    query = update.callback_query
    query.answer()
    if query.data == "buy_premium":
        paid_users.add(query.from_user.id)
        query.edit_message_text("✅ Успешно! Пиши /card.")

if __name__ == '__main__':
    # Вот этот старый способ запуска работает всегда
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher
    
    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("card", card))
    dp.add_handler(CommandHandler("buy", buy))
    dp.add_handler(CallbackQueryHandler(button_handler))
    
    print("Бот запущен...")
    updater.start_polling()
    updater.idle()

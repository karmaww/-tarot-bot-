import os
import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, CallbackQueryHandler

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

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет 🔮 Я — Таро-Шёпот.\nНапиши /card, чтобы вытянуть карту.\nНапиши /buy для доступа к безлимиту.")

async def card(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    name = random.choice(list(cards.keys()))
    meaning = cards[name]
    
    if user_id not in paid_users:
        await update.message.reply_text(f"🎴 Твоя карта: **{name}**\n\n{meaning}\n\n💎 Хочешь безлимит? Нажми /buy.", parse_mode='Markdown')
    else:
        await update.message.reply_text(f"🎴 Твоя карта: **{name}**\n\n{meaning}\n\n✨ Спасибо за подписку!", parse_mode='Markdown')

async def buy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("Купить безлимит (100 ⭐️)", callback_data="buy_premium")]]
    await update.message.reply_text("💎 Безлимитный доступ:", reply_markup=InlineKeyboardMarkup(keyboard))

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "buy_premium":
        paid_users.add(query.from_user.id)
        await query.edit_message_text("✅ Успешно! Пиши /card.")

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("card", card))
    app.add_handler(CommandHandler("buy", buy))
    app.add_handler(CallbackQueryHandler(button_handler))
    print("Бот запущен...")
    app.run_polling()

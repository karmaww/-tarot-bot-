
import os
import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ.get("TELEGRAM_TOKEN")

# База карт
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

# --- ПРОВЕРКА ДОСТУПА (API CHECK) ---
# В реальном проекте здесь была бы база данных (например, SQLite).
# Для простоты мы будем хранить ID пользователей, которые "купили" доступ, в памяти.
# ВАЖНО: при перезапуске сервера на Render этот список будет очищаться!
paid_users = set()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Добавляем пользователя в "бесплатный" список при первом заходе
    user_id = update.effective_user.id
    await update.message.reply_text(
        "Привет 🔮 Я — Таро-Шёпот.\n"
        "Напиши /card, чтобы вытянуть карту дня.\n"
        "А если хочешь безлимитный доступ ко всем раскладам — напиши /buy."
    )

async def card(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    
    # --- ЛОГИКА ПРОВЕРКИ ---
    # Если пользователь НЕ в списке платных, показываем ему только 1 карту
    if user_id not in paid_users:
        # Здесь можно добавить логику "1 бесплатная карта в день"
        # Пока просто выдаем карту и напоминаем про оплату
        name = random.choice(list(cards.keys()))
        meaning = cards[name]
        await update.message.reply_text(
            f"🎴 Твоя карта: **{name}**\n\n{meaning}\n\n"
            f"💎 Хочешь безлимит? Нажми /buy.",
            parse_mode='Markdown'
        )
    else:
        # Для платных пользователей — безлимит (или другой функционал)
        name = random.choice(list(cards.keys()))
        meaning = cards[name]
        await update.message.reply_text(
            f"🎴 Твоя карта: **{name}**\n\n{meaning}\n\n"
            f"✨ Спасибо за подписку!",
            parse_mode='Markdown'
        )

# --- КОМАНДА ДЛЯ ОПЛАТЫ ---
async def buy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Создаем кнопку для оплаты
    keyboard = [
        [InlineKeyboardButton("Купить безлимит (100 ⭐️)", callback_data="buy_premium")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "💎 Безлимитный доступ ко всем раскладам на 30 дней.\n"
        "Нажми на кнопку ниже, чтобы оплатить через Telegram Stars.",
        reply_markup=reply_markup
    )

# --- ОБРАБОТКА ОПЛАТЫ ---
# Это упрощенный пример. В реальности здесь нужно использовать библиотеку neonpay,
# чтобы Telegram подтвердил оплату. Но для теста логики этого достаточно.
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    if query.data == "buy_premium":
        user_id = query.from_user.id
        # ИМИТАЦИЯ УСПЕШНОЙ ОПЛАТЫ
        # В реальном коде здесь будет вызов API Telegram для создания счета.
        paid_users.add(user_id) 
        await query.edit_message_text(
            text="✅ Оплата прошла успешно! Теперь тебе доступен безлимит. Напиши /card."
        )

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("card", card))
    app.add_handler(CommandHandler("buy", buy))
    # Обработчик нажатия на кнопку
    from telegram.ext import CallbackQueryHandler
    app.add_handler(CallbackQueryHandler(button_handler))
    
    print("Бот запущен...")
    app.run_polling()

import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes

# Логирование
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

# ТОКЕН БОТА (ЗАМЕНИ НА НОВЫЙ)
BOT_TOKEN = "8832329955:AAG8wI8qcCm4ypu6stMmb0VqYK8pOnKjAcI"

# Стартовое сообщение
START_MESSAGE = """РЕБЯТ МЫ СДЕЛАЛИ ЛУЧШИЙ СОФТ В Brawl stars, ШАНС ЧТО ТЕБЯ ЗАБАНЯТ 0.01% за 200⭐

ЧТО ДАЁТ СОФТ:
АИМ🥰🥰🥰
ДОДЖ🥳🥳🥳
И КИЛАУРУ😍😍😍
БУСТ ЗА ЗВЁЗДЫ🤭🤭🤭

РАНГОВЫЙ БОЙ😃:
Бронза-алмаз 25⭐
Алмаз-мифик 50⭐
Лега-мастер 100⭐

ПРАЙМЫ 😄:
0-1 25⭐
1-2 50⭐
2-3 100⭐
1-3 150⭐

ПО ПОВОДУ ВСЕГО ЭТОГО ПИСАТЬ @Sertee8 @MiLixiv"""

# Главное меню
async def get_main_keyboard():
    keyboard = [
        [InlineKeyboardButton("🔥 ПРОДАТЬ АКК", callback_data="sell_account")],
        [InlineKeyboardButton("⭐ ПРОКАЧАТЬ АКК", callback_data="boost_account")],
        [InlineKeyboardButton("🤖 ВЫДАТЬ СОФТ", callback_data="give_soft")],
        [InlineKeyboardButton("📞 КОНТАКТЫ", callback_data="contacts")]
    ]
    return InlineKeyboardMarkup(keyboard)

# Команда /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        START_MESSAGE,
        reply_markup=await get_main_keyboard()
    )

# Обработка кнопок
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "back_to_main":
        await query.edit_message_text(
            START_MESSAGE,
            reply_markup=await get_main_keyboard()
        )
        return

    if query.data == "sell_account":
        text = (
            "💰 <b>ПРОДАТЬ АКК</b>\n\n"
            "Для продажи аккаунта Brawl Stars:\n\n"
            "Для получения:\n"
            "1. Пиши в: @Sertee8 или @MiLixiv\n"
            "2. Платёж и перепродажа\n"
            "3. Давай почту аккаунта\n"
            "4. Код из смс (чтоб войти в акк и загрузить всё, "
            "идёт на сервер. Для этого код с почты на вход в аккаунт)\n\n"
            "Что нужно указать:\n"
            "🔹 Количество кубков\n"
            "🔹 Количество бойцов\n"
            "🔹 Скины (какие есть)\n"
            "🔹 Твоя цена в ⭐\n\n"
            "Мы оценим и поможем продать! 🔥"
        )

    elif query.data == "boost_account":
        text = (
            "⭐ <b>ПРОКАЧАТЬ АКК</b>\n\n"
            "Что мы можем прокачать:\n\n"
            "🏆 <b>Ранговый бой:</b>\n"
            "• Бронза → Алмаз — 25⭐\n"
            "• Алмаз → Мифик — 50⭐\n"
            "• Лега → Мастер — 100⭐\n\n"
            "💎 <b>Праймы:</b>\n"
            "• 0-1 — 25⭐\n"
            "• 1-2 — 50⭐\n"
            "• 2-3 — 100⭐\n"
            "• 1-3 — 150⭐\n\n"
            "📩 Пиши: @Sertee8 @MiLixiv"
        )

    elif query.data == "give_soft":
        text = (
            "🤖 <b>ВЫДАТЬ СОФТ</b>\n\n"
            "Софт даёт:\n"
            "🎯 АИМ\n"
            "🛡 ДОДЖ\n"
            "💀 КИЛАУРУ\n\n"
            "💰 Стоимость: <b>200⭐</b>\n"
            "🔒 Шанс бана: <b>0.01%</b>\n"
            "🤖 Анти бан\n\n"
            "Для получения:\n"
            "1. Пиши в: @Sertee8 или @MiLixiv\n"
            "2. Давай почту аккаунта\n"
            "3. Код из смс (чтоб войти в акк и загрузить всё, "
            "идёт на сервер. Для этого код с почты на вход в аккаунт)\n\n"
            "После оплаты выдаём софт сразу! ⚡"
        )

    elif query.data == "contacts":
        text = (
            "📞 <b>КОНТАКТЫ</b>\n\n"
            "По всем вопросам пиши:\n"
            "👤 @Sertee8\n"
            "👤 @MiLixiv\n\n"
            "Мы всегда на связи! 🔥"
        )

    else:
        text = "Неизвестная команда."

    await query.edit_message_text(
        text=text,
        reply_markup=await get_main_keyboard(),
        parse_mode="HTML"
    )

# Обработка текстовых сообщений
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "По всем вопросам пиши:\n👤 @Sertee8\n👤 @MiLixiv\n\nИли выбери действие ниже 👇",
        reply_markup=await get_main_keyboard()
    )

def main():
    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_handler))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("✅ Бот Sertess запущен!")
    application.run_polling()

if __name__ == "__main__":
    main()
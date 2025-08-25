from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

# 🔑 Конфигурация
TOKEN = "8472102760:AAEXCmSkqVIW4rQOkYi-J4f_e6dKF3UemAU"
CHANNEL_ID = -1002775499062

WELCOME_TEXT = (
    "⚡ ECLAIR Studio-ға қош келдіңіз! 🤗\n\n"
    "👋 Сіз біздің ресми ботымызға қосылдыңыз! 🎉\n"
    "📌 Төмендегі батырманы басып, жабық каналымызға кіре аласыз. 🚀\n\n"
    "📌 Мұнда сізді күтеді:\n"
    "• 🆕 Жаңа дорамалар\n"
    "• 🎙 Қазақша дыбыстау\n"
    "• 🔥 Алғашқы анонстар\n"
    "💡 Маңызды:\n"
    "📝 Посттарға реакция қалдырып, бізді қолдап отырыңыз — бұл біз үшін өте маңызды 💫\n\n"
    "💳 Kaspi арқылы қолдау: 4400430273069242 (Самад А.)\n"
    "------------------------------\n"
    "🤖 Bot жасаған: @Di_Yu_Tian_Shi"
)

INFO_TEXT = (
    "ℹ️ Егер де админге сұрағыңыз болса — @Eclair_manager_bot"
)

# /start командасы → бірреттік сілтеме жасау + екі хабарлама
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    invite_link = await context.bot.createChatInviteLink(
        chat_id=CHANNEL_ID,
        member_limit=1,
        creates_join_request=False
    )

    keyboard = [[InlineKeyboardButton("⚡ ECLAIR Studio-ға ҚОСЫЛУ ✨", url=invite_link.invite_link)]]
    reply_markup = InlineKeyboardMarkup(keyboard)

    # 1️⃣ Сәлемдесу + батырма
    await update.message.reply_text(WELCOME_TEXT, reply_markup=reply_markup)
    # 2️⃣ Қосымша ақпарат
    await update.message.reply_text(INFO_TEXT)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    print("🤖 Бот іске қосылды...")
    app.run_polling()

if __name__ == "__main__":
    main()
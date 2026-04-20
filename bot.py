"""
StarvellBot — Telegram бот для продажи ключей активации
Принимает Telegram Stars → генерирует ключ → присылает пользователю
"""
import os
import random
import string
from datetime import datetime
from telegram import Update, LabeledPrice, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, MessageHandler,
    PreCheckoutQueryHandler, ContextTypes, filters
)

BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN")
STARS_PRICE = 50  # цена в Stars (1 Star ≈ 0.013$, 50 Stars ≈ 0.65$)

def gen_key() -> str:
    """Генерирует ключ активации на текущий месяц."""
    now = datetime.now()
    yy = str(now.year)[2:]
    mm = str(now.month).zfill(2)
    chars = "0123456789ABCDEF"
    rand = "".join(random.choices(chars, k=8))
    body = yy + mm + rand
    checksum = sum(ord(c) for c in body) % 256
    check = format(checksum, "02X")
    full = "SB" + body + check
    # Форматируем: SBxx-xxxx-xxxx-xxxx
    return "-".join(full[i:i+4] for i in range(0, len(full), 4))

async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Привет! Я StarvellBot.\n\n"
        "🚀 Продаю ключи активации для расширения StarvellBot.\n"
        "Ключ даёт доступ к **автоподнятию лотов** на Starvell.com на 1 месяц.\n\n"
        "💫 Цена: 50 Telegram Stars / месяц\n\n"
        "Нажми /buy чтобы купить ключ.",
        parse_mode="Markdown"
    )

async def buy(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await ctx.bot.send_invoice(
        chat_id=update.effective_chat.id,
        title="🚀 AutoRaise — ключ активации",
        description=(
            f"Ключ активации для автоподнятия лотов на Starvell.com.\n"
            f"Действует до конца {datetime.now().strftime('%B %Y')}."
        ),
        payload="autoraise_key",
        currency="XTR",  # Telegram Stars
        prices=[LabeledPrice("AutoRaise (1 месяц)", STARS_PRICE)],
        provider_token="",  # пустой для Stars
    )

async def precheckout(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    query = update.pre_checkout_query
    if query.invoice_payload != "autoraise_key":
        await query.answer(ok=False, error_message="Что-то пошло не так.")
    else:
        await query.answer(ok=True)

async def successful_payment(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    key = gen_key()
    now = datetime.now()
    await update.message.reply_text(
        f"✅ Оплата прошла успешно!\n\n"
        f"🔑 Твой ключ активации:\n"
        f"`{key}`\n\n"
        f"📅 Действует до конца {now.strftime('%B %Y')}.\n\n"
        f"Как активировать:\n"
        f"1. Открой StarvellBot на сайте starvell.com\n"
        f"2. Перейди в Настройки → Лоты\n"
        f"3. Введи ключ и нажми Активировать\n\n"
        f"⚠️ Ключ одноразовый и привязан к текущему месяцу.",
        parse_mode="Markdown"
    )

async def help_cmd(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📋 Команды:\n"
        "/start — начало\n"
        "/buy — купить ключ (50 ⭐)\n"
        "/help — помощь\n\n"
        "По вопросам: @your_username"
    )

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("buy", buy))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(PreCheckoutQueryHandler(precheckout))
    app.add_handler(MessageHandler(filters.SUCCESSFUL_PAYMENT, successful_payment))
    print("Bot started...")
    app.run_polling()

if __name__ == "__main__":
    main()

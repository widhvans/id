import logging
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes
from config import BOT_TOKEN

# Logging setup
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# --- DUMMY DATA (Yahan aap apna data ya database jod sakte hain) ---
DATA_STORE = {
    "Group": [
        {"name": "Python Developers", "id": "-100123456789"},
        {"name": "Gaming Community", "id": "-100987654321"},
    ],
    "Channel": [
        {"name": "Tech News Daily", "id": "-100112233445"},
        {"name": "Crypto Alerts", "id": "-100556677889"},
    ],
    "User": [
        {"name": "Amit Sharma", "id": "12345678"},
        {"name": "Rohan Das", "id": "87654321"},
    ],
    "Bot": [
        {"name": "Manager Bot", "id": "55667788"},
        {"name": "Music Player", "id": "99887766"},
    ]
}

# --- START COMMAND (Tile Window Open Karega) ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Start command run karne par neeche 4 tiles (buttons) open honge.
    """
    # 2x2 Grid Layout for Tiles
    keyboard = [
        [KeyboardButton("👥 Group"), KeyboardButton("📢 Channel")],
        [KeyboardButton("👤 User"), KeyboardButton("🤖 Bot")]
    ]
    
    # resize_keyboard=True se buttons compact (tile jaise) dikhte hain
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=False)

    await update.message.reply_text(
        "👋 **ID Manager Bot Started**\n\n"
        "Neeche diye gaye Tiles me se category select karein:",
        reply_markup=reply_markup,
        parse_mode="Markdown"
    )

# --- HANDLE CATEGORY SELECTION (Tile Click) ---
async def handle_category(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Jab user tile par click karega, ye function list dikhayega.
    """
    text = update.message.text
    category = text.replace("👥 ", "").replace("📢 ", "").replace("👤 ", "").replace("🤖 ", "") # Icon hatana

    if category in DATA_STORE:
        items = DATA_STORE[category]
        
        # List banana (Inline Buttons ke roop me)
        keyboard = []
        for item in items:
            # Button ka data format: "SELECT|Category|Name|ID"
            callback_data = f"SEL|{category}|{item['name']}|{item['id']}"
            keyboard.append([InlineKeyboardButton(f"{item['name']}", callback_data=callback_data)])
        
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            f"📂 **{category} List**\nSelect karein ID copy karne ke liye:",
            reply_markup=reply_markup,
            parse_mode="Markdown"
        )
    else:
        await update.message.reply_text("❌ Unknown category.")

# --- HANDLE SELECTION (ID Dena) ---
async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Jab user list me se kisi item par click karega to ID milegi.
    """
    query = update.callback_query
    await query.answer() # Loading animation band karne ke liye

    data = query.data.split("|")
    
    if data[0] == "SEL":
        category = data[1]
        name = data[2]
        item_id = data[3]

        # ID ko `code` format me bhejna taaki copy ho sake
        response_text = (
            f"✅ **Selected:** {name} ({category})\n\n"
            f"🆔 ID: `{item_id}`\n\n"
            f"(Tap on ID to copy)"
        )

        # Purane message ko edit karke ID dikhana (ya naya msg bhejna)
        await query.message.reply_text(response_text, parse_mode="Markdown")

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    # Handlers
    app.add_handler(CommandHandler("start", start))
    
    # Tile Button Text Handler (Regex se check karega)
    app.add_handler(MessageHandler(filters.Regex(r'^(👥 Group|📢 Channel|👤 User|🤖 Bot)$'), handle_category))
    
    # List Selection Handler
    app.add_handler(CallbackQueryHandler(button_click))

    print("Bot is running without Web URL...")
    app.run_polling()

if __name__ == "__main__":
    main()

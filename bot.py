import logging
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, KeyboardButtonRequestChat, KeyboardButtonRequestUsers
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from config import BOT_TOKEN

# Logging setup
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Start command: Neeche 4 Tiles open karega.
    Har button Telegram ki NATIVE list open karega.
    """
    
    # --- Button 1: Group Select Karne ke liye ---
    # chat_is_channel=False matlab Group
    btn_group = KeyboardButton(
        text="👥 Select Group",
        request_chat=KeyboardButtonRequestChat(
            request_id=1, 
            chat_is_channel=False,
            bot_is_member=False # True rakhne se wahi group dikhenge jaha bot add hai
        )
    )

    # --- Button 2: Channel Select Karne ke liye ---
    # chat_is_channel=True matlab Channel
    btn_channel = KeyboardButton(
        text="📢 Select Channel",
        request_chat=KeyboardButtonRequestChat(
            request_id=2, 
            chat_is_channel=True,
            bot_is_member=False
        )
    )

    # --- Button 3: User Select Karne ke liye ---
    # request_is_bot=False matlab sirf Insaan (Users) dikhenge
    btn_user = KeyboardButton(
        text="👤 Select User",
        request_users=KeyboardButtonRequestUsers(
            request_id=3, 
            user_is_bot=False 
        )
    )

    # --- Button 4: Bot Select Karne ke liye ---
    # request_is_bot=True matlab sirf Bots dikhenge
    btn_bot = KeyboardButton(
        text="🤖 Select Bot",
        request_users=KeyboardButtonRequestUsers(
            request_id=4, 
            user_is_bot=True
        )
    )

    # 2x2 Layout Tiles
    keyboard = [
        [btn_group, btn_channel],
        [btn_user, btn_bot]
    ]

    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

    await update.message.reply_text(
        "👋 **ID Manager Bot**\n\n"
        "Neeche diye gaye Tiles par click karein aur list se select karein.\n"
        "Bot aapko uski **Real ID** nikaal kar dega.",
        reply_markup=reply_markup,
        parse_mode="Markdown"
    )

async def handle_chat_shared(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Jab user koi Group ya Channel select karega"""
    chat_info = update.message.chat_shared
    chat_id = chat_info.chat_id
    
    # Pata lagana ki Group hai ya Channel (Request ID se)
    req_id = chat_info.request_id
    category = "Channel" if req_id == 2 else "Group"

    await update.message.reply_text(
        f"📂 **Category:** {category}\n"
        f"🆔 **ID:** `{chat_id}`",
        parse_mode="Markdown"
    )

async def handle_users_shared(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Jab user koi User ya Bot select karega"""
    users_info = update.message.users_shared
    
    # Users ki list aati hai (lekin humne single select rakha hai)
    for user_id in users_info.user_ids:
        # Pata lagana ki Bot hai ya User (Request ID se)
        req_id = users_info.request_id
        category = "Bot" if req_id == 4 else "User"

        await update.message.reply_text(
            f"👤 **Category:** {category}\n"
            f"🆔 **ID:** `{user_id}`",
            parse_mode="Markdown"
        )

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    # Start Command
    app.add_handler(CommandHandler("start", start))

    # Handler: Jab user Group/Channel select kare
    app.add_handler(MessageHandler(filters.StatusUpdate.CHAT_SHARED, handle_chat_shared))

    # Handler: Jab user User/Bot select kare
    app.add_handler(MessageHandler(filters.StatusUpdate.USERS_SHARED, handle_users_shared))

    print("Bot is running with Native Selection List...")
    app.run_polling()

if __name__ == "__main__":
    main()
    

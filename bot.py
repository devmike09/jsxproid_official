import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# ==========================================
# CONFIGURATION
# ==========================================
# 1. Replace with your actual bot token from @BotFather
TOKEN = "8735247181:AAFnbNpnAs14w_63XR_BB-atgqstzPKrSoM"

# 2. Your channel username (must include the @ symbol)
CHANNEL_USERNAME = "@jsxproid_official"

# Initialize the bot
bot = telebot.TeleBot(TOKEN)

def check_membership(user_id):
    """Checks if a user is a member of the required channel."""
    try:
        member = bot.get_chat_member(CHANNEL_USERNAME, user_id)
        # Check if the user's status is one of the allowed member types
        if member.status in ['member', 'administrator', 'creator']:
            return True
        return False
    except Exception as e:
        print(f"Error checking membership: {e}")
        # IMPORTANT: If the bot is not an admin in the channel, it will throw an error.
        return False

@bot.message_handler(commands=['start'])
def send_welcome(message):
    """Handles the /start command."""
    user_id = message.from_user.id
    
    if check_membership(user_id):
        # User is already a member, proceed with standard bot functionality
        bot.reply_to(message, "🎉 Welcome back! You are verified. How can I help you today?")
    else:
        # User is not a member, send the prompt to join
        markup = InlineKeyboardMarkup()
        join_button = InlineKeyboardButton("📢 Join Channel", url="https://t.me/jsxproid_official")
        check_button = InlineKeyboardButton("✅ I have joined", callback_data="check_join")
        
        markup.add(join_button)
        markup.add(check_button)
        
        bot.send_message(
            message.chat.id, 
            "👋 Hello! To use this bot, you must first join our official channel.", 
            reply_markup=markup
        )

@bot.callback_query_handler(func=lambda call: call.data == "check_join")
def handle_check_join(call):
    """Handles the 'I have joined' button click."""
    user_id = call.from_user.id
    
    if check_membership(user_id):
        # Successful verification
        bot.answer_callback_query(call.id, "Verification successful! Thank you for joining.")
        bot.send_message(call.message.chat.id, "🎉 Welcome! You can now use all the features of the bot.")
        # Remove the previous "please join" message to keep the chat clean
        bot.delete_message(call.message.chat.id, call.message.message_id)
    else:
        # User still hasn't joined
        bot.answer_callback_query(call.id, "❌ You haven't joined the channel yet! Please join to continue.", show_alert=True)

# Start the bot
if __name__ == "__main__":
    print("🤖 Bot is up and running! Press Ctrl+C to stop.")
    bot.infinity_polling()

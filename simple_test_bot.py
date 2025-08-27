import os
import telebot

# Token del bot (da variabile d'ambiente)
BOT_TOKEN = os.getenv('BOT_TOKEN')
bot = telebot.TeleBot(BOT_TOKEN)

# Handler per /start
@bot.message_handler(commands=['start'])
def start_command(message):
    bot.reply_to(message, "Ciao! Il bot funziona correttamente!")

# Handler per /test
@bot.message_handler(commands=['test'])
def test_command(message):
    bot.reply_to(message, "Test ricevuto!")

# Handler per tutti gli altri messaggi
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"Hai scritto: {message.text}")

if __name__ == "__main__":
    print("Bot avviato!")
    bot.infinity_polling()
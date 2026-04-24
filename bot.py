import telebot
bot = telebot.TeleBot('8688050406:AAHp3ahCvS7ntd3Bvx5JvQsrsinB1ehdRPc')
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id,'kot')










bot.polling(none_stop=True)

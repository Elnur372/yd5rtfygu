import telebot

TOKEN = '8409292274:AAFWumDP-mPg3F5sOf19FdE2NIL4kxD9nyc'

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    keyboard = telebot.types.ReplyKeyboardMarkup(row_width=1, resize_keyboard=True)
    
    button1 = telebot.types.KeyboardButton('Louis Vuitton')       # 1
    button2 = telebot.types.KeyboardButton('Louis Vuitton perfume')     # 2
    button3 = telebot.types.KeyboardButton('Video-Louis Vuitton')  # 3
    button4 = telebot.types.KeyboardButton('Help')        # 4
    button5 = telebot.types.KeyboardButton('Audio')       # 5
    
    keyboard.add(button1, button2, button3, button4, button5)
    
    bot.send_message(message.chat.id, "Welcome to my shopping bot! Please choose an option:", reply_markup=keyboard)

@bot.message_handler(func=lambda message: message.text == 'Louis Vuitton')
def send_LuisVuitton(message):
    with open('image copy 4.png', 'rb') as img:
        bot.send_photo(message.chat.id, img, caption="This is the first shirt. Nice!")

@bot.message_handler(func=lambda message: message.text == 'Louis Vuitton perfume')
def send_LuisVuitton_perfume(message):
    with open('image copy 5.png', 'rb') as img:
        bot.send_photo(message.chat.id, img, caption="this is good perfume!")

@bot.message_handler(func=lambda message: message.text == 'Video-Louis Vuitton')
def send_LuisVuitton_video(message):
    with open('video_2025-08-01_12-04-04.mp4', 'rb') as vid:
        bot.send_video(message.chat.id, vid, caption="it is a video!")

@bot.message_handler(func=lambda message: message.text == 'Help')
def send_LuisVuitton_help(message):
    bot.send_message(message.chat.id, "This is a help message. Type /start to start working with the bot.")

@bot.message_handler(func=lambda message: message.text == 'Audio')
def send_LuisVuitton_audio(message):
    with open('some_body-once-told-me.mp3', 'rb') as audio:
        bot.send_audio(message.chat.id, audio, caption="This is an audio message.")

bot.polling()
 














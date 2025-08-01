# import telebot
# from time import sleep

# # Токен бота
# TOKEN = '8422256654:AAGLeLuEUnVohrjNXIji9auaC9Fm4YIke7s'

# bot = telebot.TeleBot(TOKEN)

# # Обработка команды /start
# @bot.message_handler(commands=['start'])
# def start(message):
#     bot.send_message(message.chat.id, 'Привет, я бот. Чем могу помочь?')

# # Обработка текстовых сообщений
# @bot.message_handler(content_types=['text'])
# def handle_text(message):
#     text = message.text.lower()

#     if text == "привет":
#         bot.send_message(message.chat.id, 'Привет! Как ты?')
#     elif text == "все хорошо":
#         sleep(2)
#         bot.send_message(message.chat.id, 'Пойдет! А сам как, чувак?')
#     elif text == "какие новости":
#         sleep(2)
#         bot.send_message(message.chat.id, 'Пока ничего нового.')
#     elif text == "что делаешь?":
#         sleep(2)
#         bot.send_message(message.chat.id, 'В данный момент общаюсь с тобой.')
#     else:
#         bot.send_message(message.chat.id, 'Не понимаю, попробуй по-другому.')

# # Запуск бота
# bot.infinity_polling()



























































































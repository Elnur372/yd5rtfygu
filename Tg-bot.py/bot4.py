import telebot
import os   
import random
import json

TOKEN = '8410401593:AAGSUaOgg9njeUnvIS47o3NQgIdGdRH4ab4'  
bot = telebot.TeleBot(TOKEN)
if not os.path.exists("Perdej"):
    os.makedirs("Perdej")
@bot.message_handler(content_types=['photo', 'document'])
def handle_files(message):
    if message.content_type == 'photo':
        file_info = bot.get_file(message.photo[-1].file_id)
        downloaded_file = bot.download_file(file_info.file_path)
        filename = f"photo_{message.chat.id}_{file_info.file_unique_id}.jpg"
    elif message.content_type == 'document':
        file_info = bot.get_file(message.document.file_id)
        downloaded_file = bot.download_file(file_info.file_path)
        filename = message.document.file_name
    file_path = os.path.join("uploads", filename)
    with open(file_path, 'wb') as f:
        f.write(downloaded_file)
    bot.send_message(message.chat.id, "Файл сохранен!")

user_guesses = {}

@bot.message_handler(commands=['start'])
def start_handler(message):
    bot.send_message(message.chat.id, "Привет! Я бот. Используй /guess для игры угадай число от 1 до 100: или /word для изучения еанглиш слов.")
    new_game(message)

@bot.message_handler(commands=['guess'])
def new_game(message):
    number = random.randint(1, 100)
    user_guesses[message.chat.id] = number
    bot.send_message(message.chat.id, "Я загадал число от 1 до 100. Попробуй угадать!")

@bot.message_handler(func=lambda m: m.chat.id in user_guesses and m.text.isdigit())
def handle_guess(message):
    guess = int(message.text)
    target = user_guesses[message.chat.id]

    if guess < target:
        bot.send_message(message.chat.id, "Моё число больше.")
    elif guess > target:
        bot.send_message(message.chat.id, "Моё число меньше.")
    else:
        bot.send_message(message.chat.id, "Поздравляю! Ты угадал число а дщв ю байбы ")
        del user_guesses[message.chat.id]
words = {
    "apple": "яблоко",
    "dog": "собака",
    "sun": "солнце",
    "house": "дом",
    "book": "книга",
    "perdej": "пердеж"
}
user_stats = {}
@bot.message_handler(commands=['word'])
def send_random_word(message):
    word = random.choice(list(words.keys()))
    user_stats[message.chat.id] = word
    bot.send_message(message.chat.id, f"Как переводится слово: *{word}*?", parse_mode='Markdown')
@bot.message_handler(func=lambda m: m.chat.id in user_stats)
def check_translation(message):
    word = user_stats[message.chat.id]
    correct_translation = words[word].lower()
    user_answer = message.text.strip().lower()
    if user_answer == correct_translation:
        bot.send_message(message.chat.id, " Правильно! а лов ю байбы")
    else:
        bot.send_message(message.chat.id, f" Неправильно. Правильный перевод: *{correct_translation}*", parse_mode='Markdown')
    del user_stats[message.chat.id]
bot.polling(none_stop=True)

























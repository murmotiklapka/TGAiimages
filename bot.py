import telebot
import os
from telebot.types import ReplyKeyboardMarkup, KeyboardButton
from config import API_TOKEN
from logic import generate_image
from config import APIkey

bot = telebot.TeleBot(API_TOKEN)

models =  ['flux']
params =  ['ширена', 'высота', 'модель']
px_x = 8192
px_y = 8192
model = 'flux'

def gen_markup(rows):
    markup = ReplyKeyboardMarkup(one_time_keyboard=True)
    markup.row_width = 2
    for row in rows:
        markup.add(KeyboardButton(row))
    return markup

@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, "Я бот который может сгенерировать картинку по промпту.\nВ будущем можно будет использовать команду /params длля настройки.\nПока пробуй просто написать промпт(лучше на английском).")
    
@bot.message_handler(commands=['params'])
def set_params(message):
    global params
    bot.send_message(message.chat.id, "Выбери категорию", reply_markup=gen_markup(params))
    bot.register_next_step_handler(message, get_colum)

def get_colum(message):
    global params
    if message.text in params:
        if message.text == 'ширена':
            bot.send_message(message.chat.id, "Введи ширену в пикселях")
            bot.register_next_step_handler(message, set_width)
        elif message.text == 'высота':
            bot.send_message(message.chat.id, "Введи высоту в пикселях")
            bot.register_next_step_handler(message, set_height)
        elif message.text == 'модель':
            bot.send_message(message.chat.id, "Введи модель", reply_markup=gen_markup(models))
            bot.register_next_step_handler(message, set_model)
        else:
            bot.send_message(message.chat.id, "Неизвестная команда")

def set_width(message):
    global px_x
    px_x = int(message.text)
    if int(message.text) > 100 and int(message.text) < 8193:
        px_x = int(message.text)
        bot.send_message(message.chat.id, f"Ширена установлена на {px_x} пикселей")
    else:
        bot.send_message(message.chat.id, "Пожалуйста введи число больше 100 и меньше 8193")
        bot.register_next_step_handler(message, set_width)

def set_height(message):
    global px_y
    px_y = int(message.text)
    if int(message.text) > 100 and int(message.text) < 8193:
        px_y = int(message.text)
        bot.send_message(message.chat.id, f"Высота установлена на {px_y} пикселей")
    else:
        bot.send_message(message.chat.id, "Пожалуйста введи число больше 100 и меньше 8193")
        bot.register_next_step_handler(message, set_height)

def set_model(message):
    global models
    if message.text in models:
        model = message.text
        bot.send_message(message.chat.id, f"Модель установлена на {model}")
    else:
        bot.send_message(message.chat.id, "Неизвестная модель")
        bot.register_next_step_handler(message, set_model)

@bot.message_handler(func=lambda message: True)
def echo_message(message):
    status_msg = bot.send_message(message.chat.id, "Генерация картинки...")
    bot.send_chat_action(message.chat.id, 'upload_photo')
    
    generate_image(message.text, px_y, px_x, model, APIkey)

    with open("response.jpg", "rb") as file:
        bot.send_photo(message.chat.id, file)

    os.remove("response.jpg")
    bot.delete_message(message.chat.id, status_msg.message_id)


bot.infinity_polling()

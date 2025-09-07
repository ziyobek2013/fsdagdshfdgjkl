from telebot import TeleBot
from keyboard import*
import db

token = "7968751856:AAFkkdHRr6lxwZJxm3SNALFIgl6KNyqLqyY"
bot = TeleBot(token)

userinfo = {}
user_info_insert = db.User_info()

@bot.message_handler(commands=['start'])
def start(message):
    print("Bot ishlashni boshladi")
    chat_id = message.chat.id
    bot.send_message(chat_id, "Assalomu Aleykum ismingizni kiriting")
    bot.register_next_step_handler(message, works)

def works(message):
    username = message.text
    chat_id = message.chat.id
    bot.send_message(chat_id, "kunlik vazifangizni kiriting. MISOL UCHUN :KITOB,MASHINA,ISH ")
    bot.register_next_step_handler(message, saqlash,username)

def saqlash(message,username):
    qil = message.text
    chat_id = message.chat.id
    userinfo["user"] = username
    userinfo["vazifa"] = qil
    user = userinfo["user"]
    vazifa = userinfo["vazifa"]

    user_info_insert.insert_user_info(user, vazifa)
    print("Ma'lumotlar saqlandi")

    bot.send_message(chat_id, "Ma'lumotlaringiz qabul qilindi",reply_markup=general_menu())
    bot.register_next_step_handler(message, asdfghjkl)
def asdfghjkl(message):
    chat_id = message.chat.id
    if message.text == "tugadi":
        user_info_insert.change_column_info()
        bot.send_message(chat_id, "Siz kunlik vazifalarni bajardingiz")

bot.polling(non_stop=True)

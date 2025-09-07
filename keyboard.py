from telebot import types

def general_menu():
    keyboards = types.ReplyKeyboardMarkup(resize_keyboard=True)
    the_end = types.KeyboardButton("tugadi")
    keyboards.row(the_end)
    return keyboards
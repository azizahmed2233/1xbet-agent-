import telebot
from telebot import types
import os

# ضع التوكن الخاص بك هنا
TOKEN = "8797290884: AAHZlqAt_1t8LnxNvVnsfdKw
IyVUNZ6yWrs" 
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    btn1 = types.KeyboardButton('💳 شحن رصيد (بنكيلي)')
    btn2 = types.KeyboardButton('💰 سحب أرباح')
    btn3 = types.KeyboardButton('📊 أسعار الصرف')
    btn4 = types.KeyboardButton('📞 تواصل مع الوكيل')
    markup.add(btn1, btn2, btn3, btn4)
    
    welcome_msg = (
        "مرحباً بك في خدمة الوكيل المعتمد لموريتانيا 🇲🇷\n\n"
        "يمكنك الشحن والسحب بسرعة عبر Bankily أو Masrivi.\n"
        "يرجى اختيار الخدمة من الأسفل:"
    )
    bot.send_message(message.chat.id, welcome_msg, reply_markup=markup)

@bot.message_handler(func=lambda message: True)
def handle_messages(message):
    if message.text == '💳 شحن رصيد (بنكيلي)':
        msg = "لشحن حسابك، يرجى إرسال الـ ID الخاص بك وصورة من وصل التحويل عبر بنكيلي."
        bot.reply_to(message, msg)
    
    elif message.text == '💰 سحب أرباح':
        msg = "لسحب أرباحك، أرسل لنا الـ ID الخاص بك، المبلغ المراد سحبه، ورقم هاتفك (Bankily)."
        bot.reply_to(message, msg)
        
    elif message.text == '📊 أسعار الصرف':
        msg = "أسعار الصرف اليوم:\n\n100 وحدة = [ضع السعر هنا] أوقية\n(الأسعار متغيرة يومياً)"
        bot.reply_to(message, msg)
        
    elif message.text == '📞 تواصل مع الوكيل':
        msg = "للتواصل المباشر مع الوكيل اضغط هنا: @[a_zizahmed]"
        bot.reply_to(message, msg)

# للعمل مع Vercel
def handler(request):
    if request.method == "POST":
        # قراءة البيانات القادمة من تلجرام
        try:
            json_string = request.get_data().decode('utf-8')
            update = telebot.types.Update.de_json(json_string)
            bot.process_new_updates([update])
        except Exception as e:
            print(e)
    return "OK"


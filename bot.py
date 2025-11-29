from config import TOKEN
import telebot
import random

bot = telebot.TeleBot(TOKEN)

jokes = [
    "Почему программисты путают Хэллоуин и Рождество? Потому что Oct 31 == Dec 25!",
    "Какой у программиста любимый напиток? Java!",
    "Сколько программистов нужно, чтобы вкрутить лампочку? Ни одного, это hardware проблема!",
    "Почему Python не любит природу? Потому что у него постоянно возникают проблемы с змеями!",
    "Что сказал один байт другому? Мы встретимся в конце файла!",
    "Почему программист всегда мокрый? Потому что он постоянно в бассейне (pool)!",
    "Какой антивирус самый надежный? Тот, который написан на Python!",
    "Почему бот грустил? Потому что у него не было друзей-ботов!"
]

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Howdy, how are you doing?")

@bot.message_handler(commands=['info'])
def send_info(message):
    bot.reply_to(message, "Этот бот умеет рассказывать шутки и создавать машины!")

@bot.message_handler(commands=['joke'])
def send_joke(message):
    joke = random.choice(jokes)
    bot.reply_to(message, joke)

class Car:
    def __init__(self, color, brand):
        self.color = color
        self.brand = brand
        self.speed = 0
    
    def info(self):
        return f"🚗 Машина: {self.brand}\n🎨 Цвет: {self.color}\n💨 Текущая скорость: {self.speed} км/ч"
    
    def accelerate(self, amount=10):
        self.speed += amount
        return f"Машина {self.brand} ускорилась! Текущая скорость: {self.speed} км/ч"
    
    def brake(self):
        self.speed = max(0, self.speed - 10)
        return f"Машина {self.brand} замедлилась! Текущая скорость: {self.speed} км/ч"

@bot.message_handler(commands=['car'])
def create_car(message):
    args = telebot.util.extract_arguments(message.text)
    
    if not args:
        bot.reply_to(message, "Использование: /car цвет марка\nНапример: /car красный Toyota")
        return
    
    parts = args.split(' ', 1)
    if len(parts) < 2:
        bot.reply_to(message, "Укажите и цвет, и марку машины\nНапример: /car синий BMW")
        return
    
    color, brand = parts[0], parts[1]
    
    try:
        car = Car(color, brand)
        car_info = car.info()
        bot.reply_to(message, f"✅ Машина создана!\n\n{car_info}")
        
    except Exception as e:
        bot.reply_to(message, f"❌ Произошла ошибка при создании машины: {str(e)}")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

if __name__ == "__main__":
    print("Бот запущен...")
    bot.infinity_polling()

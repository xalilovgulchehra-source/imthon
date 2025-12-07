from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    ReplyKeyboardMarkup,
    KeyboardButton
)
import asyncio

bot_token = "8166986406:AAEVdZYfjx6F8Jxnt5CdMfi2KHlwPtfVj4U"

bot = Bot(token=bot_token)
dp = Dispatcher()

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🏠Uy hayvonlari"), KeyboardButton(text="🌲Yovoyin hayvonlar")],
        [KeyboardButton(text="🌊Suv hayvonlari"), KeyboardButton(text="🦜Qushlar")],
        [KeyboardButton(text=" Priyut📭location & admin")]
    ],
    resize_keyboard=True
)


hayvon = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🐎 Ot"), KeyboardButton(text="🐶 It"), KeyboardButton(text="🐱 Mushuk")],
        [KeyboardButton(text="🐰 Quyon"), KeyboardButton(text="🐹 Xomyak"), KeyboardButton(text="🐓 Tovuq")],
        [KeyboardButton(text="🐣 Jo‘ja"), KeyboardButton(text="🐐 Echki"), KeyboardButton(text="🐑 Qo‘y")],
        [KeyboardButton(text="🐄 Sigir"), KeyboardButton(text="🦆 O‘rdak"), KeyboardButton(text="🐕‍🦺 Ovchi it")],
        [KeyboardButton(text="Orqa")]
    ],
    resize_keyboard=True
)

er = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🦁 Sher"), KeyboardButton(text="🐯 Yo‘lbars"), KeyboardButton(text="🐆 Leopard")],
        [KeyboardButton(text="🐒 Maymun"), KeyboardButton(text="🦍 Gorilla"), KeyboardButton(text="🐘 Fil")],
        [KeyboardButton(text="🦏 Karkidon"), KeyboardButton(text="🦒 Zhirafa"), KeyboardButton(text="🐊 Timsoh")],
        [KeyboardButton(text="🐍 Ilon"), KeyboardButton(text="🐺 Bo‘ri"), KeyboardButton(text="🦊 Tulki")],
        [KeyboardButton(text="Orqa")]
    ],
    resize_keyboard=True
)

suv = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🐬 Delfin"), KeyboardButton(text="🐳 Kit"), KeyboardButton(text="🦈 Akula")],
        [KeyboardButton(text="🐟 Baliq"), KeyboardButton(text="🐠 Rangli baliq"), KeyboardButton(text="🦀 Qisqichbaqa")],
        [KeyboardButton(text="🦞 Lobster"), KeyboardButton(text="🦐 Krevetka"), KeyboardButton(text="🦑 Kalmari")],
        [KeyboardButton(text="Orqa")]
    ],
    resize_keyboard=True
)

havo = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🦅 Burgut"), KeyboardButton(text="🦉 Boyqush"), KeyboardButton(text="🕊 Kabutar")],
        [KeyboardButton(text="🦜 Tuti"), KeyboardButton(text="🦩 Flamingo"), KeyboardButton(text="🐦 Qush")],
        [KeyboardButton(text="🐧 Pingvin"), KeyboardButton(text="🐤 Jo‘ja"), KeyboardButton(text="🐓 Xo‘roz")],
        [KeyboardButton(text="Orqa")]
    ],
    resize_keyboard=True
)

@dp.message(CommandStart())
async def start(m: Message):
    await m.answer(
        f"Assalomu alaykum {m.from_user.full_name}! 😊\n"
        f"Pet Tashkent botiga xush kelibsiz!\n"
        f"Bu yerda hayvonlar haqida ma’lumot olishingiz mumkin.",
        reply_markup=menu
    )

@dp.message(F.text == "Orqa")
async def back(m: Message):
    await m.answer("Asosiy menyu:", reply_markup=menu)

@dp.message(F.text == "🏠Uy hayvonlari")
async def uy_menu(m: Message):
    await m.answer("Siz 🏠 Uy hayvonlari bo‘limidasiz!", reply_markup=hayvon)

@dp.message(F.text == "🐎 Ot")
async def ot(m: Message):
    await m.answer("https://static.culturologia.ru/files/u18476/friz-20.jpg")
    await m.answer("🐎 Ot\nJuda kuchli va tezkor. Minish, sport va yuk tashishga ishlatiladi.")

@dp.message(F.text == "🐶 It")
async def it(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRNEhyFtK8tX0-jf6Zuc1hbS0SskWCdOrkXFA&s")
    await m.answer("🐶 It\nInsonning eng sodiq do‘sti. Uy qo‘riqlaydi, yordamchi va ovchi sifatida ishlatiladi.")

@dp.message(F.text == "🐱 Mushuk")
async def mushuk(m: Message):
    await m.answer("https://nazr.uz/_next/image?url=https%3A%2F%2Fapi.nazr.uz%2Ffiles%2Fbrhdazithyiydpjudaut1736444848506.JPG&w=640&q=75")
    await m.answer("🐱 Mushuk\nMayin, chaqqon va mehribon uy hayvoni. Sichqonlarni tutadi.")

@dp.message(F.text == "🐰 Quyon")
async def quyon(m: Message):
    await m.answer("https://api.cabinet.smart-market.uz/uploads/images/ff8081819e034c335eac94ce")
    await m.answer("🐰 Quyon\nYumshoq mo‘ynali. Juda tez ko‘payadi. Mo‘yna va go‘shti uchun boqiladi.")

@dp.message(F.text == "🐹 Xomyak")
async def xomyak(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRv9ormKpi87FNDd6e2CoNznVq3ljm3xiSjEw&s")
    await m.answer("🐹 Xomyak\nKichik, uyda boqiladigan kemiruvchi.")

@dp.message(F.text == "🐓 Tovuq")
async def tovuq(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR5aE9j43brqrqmRZuwLYCa4_ToQKDTfoXvaA&s")
    await m.answer("🐓 Tovuq\nJuda keng tarqalgan. Tuxum va go‘sht uchun boqiladi.")

@dp.message(F.text == "🐣 Jo‘ja")
async def joja(m: Message):
    await m.answer("https://i.ytimg.com/vi/GeYM9WZq_Oc/hq720.jpg?sqp=-oaymwEhCK4FEIIDSFryq4qpAxMIARUAAAAAGAElAADIQj0AgKJD&rs=AOn4CLCka2jZbvZty2cO9v3zmstu9Svj0g")
    await m.answer("🐣 Jo‘ja\nTovuqning bolasi. Mayin patlar bilan qoplangan.")

@dp.message(F.text == "🐐 Echki")
async def echki(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRsSsrIvaN4mdr_BUK_d_zlPSK42AuF9XJbeA&s")
    await m.answer("🐐 Echki\nSut, go‘sht va jun uchun boqiladi.")

@dp.message(F.text == "🐑 Qo‘y")
async def qoy(m: Message):
    await m.answer("https://api.cabinet.smart-market.uz/uploads/images/ff808181902808370c60e9c7")
    await m.answer("🐑 Qo‘y\nJun, go‘sht va sut manbai.")

@dp.message(F.text == "🐄 Sigir")
async def sigir(m: Message):
    await m.answer("https://upload.wikimedia.org/wikipedia/commons/thumb/a/ae/Koe_in_weiland_bij_Gorssel.JPG/1200px-Koe_in_weiland_bij_Gorssel.JPG")
    await m.answer("🐄 Sigir\nSut, go‘sht va teri mahsulotlari uchun.")

@dp.message(F.text == "🦆 O‘rdak")
async def ordak(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSVQlGKXvyot58Zowky8x2dY1ZAMI9g4i2eOw&s")
    await m.answer("🦆 O‘rdak\nSuv yaqinida yashaydi. Tuxum va go‘sht manbai.")

@dp.message(F.text == "🐕‍🦺 Ovchi it")
async def ovchi_it(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTi9eigptvLoWd4Ra2Y1_G2VFf5nKGJci1Rdw&s")
    await m.answer("🐕‍🦺 Ovchi it\nOv uchun maxsus o‘rgatilgan zotlar.")

@dp.message(F.text == "🌲Yovoyin hayvonlar")
async def wild_menu(m: Message):
    await m.answer("Siz 🌲 Yovvoyi hayvonlar bo‘limidasiz!",reply_markup=er)


@dp.message(F.text == "🦁 Sher")
async def sher(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTI7b4atrJ-BhsQ_6ab4FB1t7wrfrbYFEdTmg&s")
    await m.answer("🦁 Sher\nO‘rmon qiroli. Kuchli yirtqich.")

@dp.message(F.text == "🐯 Yo‘lbars")
async def yolbars(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRHbhU_gSFEcbN-RZq5gNqnk0QXFBcW0BfzFw&s")
    await m.answer("🐯 Yo‘lbars\nEng katta mushuksimon. Kuchli va tez.")

@dp.message(F.text == "🐆 Leopard")
async def leopard(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTeET9hUEMB-8-cf2YEGh43E2WSLMXxc_V2nQ&s")
    await m.answer("🐆 Leopard\nDog‘li teri, chaqqon va kuchli.")

@dp.message(F.text == "🐒 Maymun")
async def maymun(m: Message):
    await m.answer("https://static.wixstatic.com/media/125d4e_fa847a2218b848bc928d1d7592158634~mv2.png/v1/fill/w_482,h_665,al_c,lg_1,q_85/125d4e_fa847a2218b848bc928d1d7592158634~mv2.png")
    await m.answer("🐒 Maymun\nAqlli va harakatchan.")

@dp.message(F.text == "🦍 Gorilla")
async def gorilla(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTmuPZ-Mxlb7QyTUF26HesnC64zod74CJZmqw&s")
    await m.answer("🦍 Gorilla\nEng yirik maymun turi.")

@dp.message(F.text == "🐘 Fil")
async def fil(m: Message):
    await m.answer("https://upload.wikimedia.org/wikipedia/commons/thumb/3/37/African_Bush_Elephant.jpg/250px-African_Bush_Elephant.jpg")
    await m.answer("🐘 Fil\nJuda katta hayvon. Xotirasi kuchli.")

@dp.message(F.text == "🦏 Karkidon")
async def karkidon(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTrtzxhP0F0s4s1kli84hOoVyi3PfO8EMZ9Ag&s")
    await m.answer("🦏 Karkidon\nQalin terili, shoxli hayvon.")

@dp.message(F.text == "🦒 Zhirafa")
async def zhirafa(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTr1Ip5rnt5SaxAW6dx6O0pWOm_duJbxN18_g&s")
    await m.answer("🦒 **Zhirafa**\nEng baland hayvon.")

@dp.message(F.text == "🐊 Timsoh")
async def timsoh(m: Message):
    await m.answer("https://upload.wikimedia.org/wikipedia/commons/thumb/f/f3/Crocodylus_mindorensis_by_Gregg_Yan_01.jpg/1200px-Crocodylus_mindorensis_by_Gregg_Yan_01.jpg")
    await m.answer("🐊 **Timsoh**\nKuchli jag‘li suv yirtqichi.")

@dp.message(F.text == "🐍 Ilon")
async def ilon(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSWnmkR60JGH5NvJOCxbZVdhTLKH8Z8A8sQkg&s")
    await m.answer("🐍 Ilon\nZaharli va zaharsiz turlari bor.")

@dp.message(F.text == "🐺 Bo‘ri")
async def bori(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRkMDWzaVqjRULu6R-rHktvNY5OkAnMkLkqLA&s")
    await m.answer("🐺 Bo‘ri\nTo‘dada yashab ov qiladi.")

@dp.message(F.text == "🦊 Tulki")
async def tulki(m: Message):
    await m.answer("https://upload.wikimedia.org/wikipedia/commons/a/a0/Red_fox.jpg")
    await m.answer("🦊 Tulki\nAyyorligi bilan mashhur.")

@dp.message(F.text == "🌊Suv hayvonlari")
async def suv_menu(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTr1Ip5rnt5SaxAW6dx6O0pWOm_duJbxN18_g&s")
    await m.answer("Siz 🌊 Suv hayvonlari bo‘limidasiz!", reply_markup=suv)

@dp.message(F.text == "🐬 Delfin")
async def delfin(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQsN31IIfRLot2xkCbj7IER9yb3t4YJYsdAbg&s")
    await m.answer("🐬 Delfin\nAqlli va do‘stona suv hayvoni.")

@dp.message(F.text == "🐳 Kit")
async def kit(m: Message):
    await m.answer("https://upload.wikimedia.org/wikipedia/commons/8/85/Macropodus_opercularis_-_front_%28aka%29.jpg")
    await m.answer("🐳 Kit\nEng yirik suv hayvoni.")

@dp.message(F.text == "🦈 Akula")
async def akula(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSLZ88zZzjJKcw67Azty5G-3PFNoR36gEk1pw&s")
    await m.answer("🦈 **Akula**\nKuchli yirtqich baliq.")




@dp.message(F.text == "🐟 Baliq")
async def baliq(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSJOpFaQkNiN8UFTVxGEkePxBCGfyGNTxh4FA&s")
    await m.answer("🐟 **Baliq**\nSuv jonzotlarining eng keng turi.")

@dp.message(F.text == "🐠 Rangli baliq")
async def rangli_baliq(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRCP9wwaeHYNgSkKZ3XJcTSH6nmhNjHbeszDQ&s")
    await m.answer("🐠 **Rangli baliq**\nAkvarium uchun mo‘ljallangan chiroyli baliqlar.")

@dp.message(F.text == "🦀 Qisqichbaqa")
async def qisqichbaqa(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQFZxBG1FWYN6drZNcO6q1YOWn-jsfTdN0SuA&s")
    await m.answer("🦀 **Qisqichbaqa**\nPanjali suv jonzoti.")

@dp.message(F.text == "🦞 Lobster")
async def lobster(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRTmXGxarnD_R3nZDmtTwBSsvKq6bvfX6fN6A&s")
    await m.answer("🦞 **Lobster**\nQimmatbaho dengiz jonzoti.")

@dp.message(F.text == "🦐 Krevetka")
async def krevetka(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRtUUA4SRFpQXSZ3s9EVlWCkj1Fe8yPI3qwZQ&s")
    await m.answer("🦐 **Krevetka**\nMayda dengiz jonzoti.")

@dp.message(F.text == "🦑 Kalmari")
async def kalmari(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRtUUA4SRFpQXSZ3s9EVlWCkj1Fe8yPI3qwZQ&s")
    await m.answer("🦑 Kalmari\nYumshoqtanli suv hayvoni.")

@dp.message(F.text == "🦜Qushlar")
async def qush_menu(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRTmXGxarnD_R3nZDmtTwBSsvKq6bvfX6fN6A&s")
    await m.answer("Siz 🦜 Qushlar bo‘limidasiz!", reply_markup=havo)

@dp.message(F.text == "🦅 Burgut")
async def burgut(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRtUUA4SRFpQXSZ3s9EVlWCkj1Fe8yPI3qwZQ&s")
    await m.answer("🦅 Burgut\nKuchli yirtqich qush.")


@dp.message(F.text == "🦉 Boyqush")
async def boyqush(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR4nLhmNRVF7OIKmzG6KDFfds6RcnubkOIBIA&s")
    await m.answer("🦉 Boyqush\nKechasi ov qiladi.")

@dp.message(F.text == "🕊 Kabutar")
async def kabutar(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS7v8-UoFeIbyFm458RWURfTAMzxuSpETOtRA&s")
    await m.answer("🕊 Kabutar\nUyiga yo‘l topa oladigan qush.")

@dp.message(F.text == "🦜 Tuti")
async def tuti(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS7v8-UoFeIbyFm458RWURfTAMzxuSpETOtRA&s")
    await m.answer("🦜 Tuti\nGapirishga o‘xshab ovoz chiqaradi.")

@dp.message(F.text == "🦩 Flamingo")
async def flamingo(m: Message):
    await m.answer("https://thumbs.dreamstime.com/b/pink-flaminga-flamingos-posing-showing-its-feathers-san-diego-zoo-194623314.jpg")
    await m.answer("🦩 **Flamingo**\nPushti rangli suv qushi.")

@dp.message(F.text == "🐦 Qush")
async def oddiy_qush(m: Message):
    await m.answer("https://www.gazeta.uz/media/img/2024/01/rshgQP17047111383000_b.jpg")
    await m.answer("🐦 Oddiy qush\nHar xil turlari mavjud.")

@dp.message(F.text == "🐧 Pingvin")
async def pingvin(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTJq2h4yh49DOgs_8cOE3Msy56cD6tHNp1ClA&s")
    await m.answer("🐧 Pingvin\nUcha olmaydi, lekin yaxshi suzadi.")

@dp.message(F.text == "🐤 Jo‘ja")
async def qush_joja(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQmTJpEnoiy0M5if6xeBZflZUMdYoA54aeuJg&s")
    await m.answer("🐤 Jo‘ja\nPatlari yumshoq kichkina qushcha.")

@dp.message(F.text == "🐓 Xo‘roz")
async def xoroz(m: Message):
    await m.answer("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQdkoX7vwnqKtCAH7FDTUZ9WTozkF6D7MvaBw&s ")
    await m.answer("🐓 Xo‘roz\nTongda qichqirishi bilan mashhur.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

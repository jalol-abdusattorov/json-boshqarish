import json

# 1 - Topshiriq:

# 1. JSON faylni o‘qib oling.
# 2. Har bir buyurtmaning umumiy summasini hisoblang.
# 3. Eng katta summali buyurtma kimga tegishli ekanini topib chiqaring.

# 👉 Bu masala e-commerce (online do‘kon) tizimlarida ishlatiladi.

# with open('orders.json', 'r', encoding='utf-8') as f:
#     buyurtmalar = json.load(f)
#     lst = []
    
#     for buyurtma in buyurtmalar:
#         sum_ = 0
#         for item in buyurtma['items']:
#             sum_ += item['price']*item['quantity']

#         lst.append(f"{buyurtma['customer_name']} {sum_}")
    
#     print(max(lst, key=lambda x: x.split()[-1]))

# 2 - Topshiriq:

# 1. JSON faylni o‘qib, barcha menyuni ko‘rsating.
# 2. Faqat `"Pizza"` kategoriyasiga tegishli taomlarni chiqaring.
# 3. Eng arzon va eng qimmat taomni aniqlang.

# 👉 Bu **restoran management system** loyihasida ishlatiladi.

# with open('menu.json', 'r', encoding='utf-8') as f:
#     main = json.load(f)
    
#     for category in main:
#         if category['category'] == 'Pizza':
#             print(f"{category['name']:<18} | {category['category']} | {category['price']:5} |")

# 3 - Topshiriq:

# 1. JSON fayldan ma’lumotlarni o‘qing.
# 2. `"Tashkent"`dan uchadigan barcha reyslarni chiqaring.
# 3. Eng qimmat va eng arzon reysni toping.

# 👉 Bu masala aviachipta bron qilish tizimi uchun juda real.

# with open('tickets.json') as f:
#     lst = []

#     for flight in json.load(f):
#         if flight['from'] == "Tashkent":
#             lst.append(f"{flight['flight']} {flight['from']} {flight['to']} {flight['price']}")
#             print(f"{flight['flight']}, {flight['from']}, {flight['to']}, {flight['to']}, {flight['price']}, {flight['seats']}")
    
#     print(max(lst, key=lambda x: x.split()[-1]))

# 4 - Topshiriq:

# 1. JSON faylni o‘qib barcha shaharlardagi ob-havoni chiqaring.
# 2. Eng issiq va eng sovuq shaharning nomini aniqlang.
# 3. O‘rtacha haroratni hisoblang.

# 👉 Bu **iqlim monitoring** loyihalarida ishlatiladi.

# with open('weather.json', 'r', encoding='utf-8') as f:
#     lst = json.load(f)
    
#     dct = {}
#     for weather in lst:
#         dct[weather['city']] = weather['temperature']
    
#     eng_issiq = max(dct.items(), key=lambda x: x[1])
#     eng_sovuq = min(dct.items(), key=lambda x: x[1])
#     print(f"Eng issiq: {eng_issiq[0]}, {eng_issiq[1]}\nEng sovuq: {eng_sovuq[0]}, {eng_sovuq[1]}")

# 5 - Topshiriq:

# 1. JSON faylni o‘qib barcha talabalarni chiqaring.
# 2. `"Python"` kursida o‘qiyotgan talabalarni alohida ajrating.
# 3. Har bir kurs bo‘yicha nechta talaba qatnashayotganini hisoblang.

# 👉 Bu masala **universitet boshqaruv tizimi**da ishlatiladi.

# with open('students.json', 'r', encoding='utf-8') as f:
#     students = json.load(f)
    
#     dct = {}
    
#     for student in students:
#         for course in student['courses']:
#             if course == 'Python':
#                 print(student['name'], student['age'], end=", ")
#             if course not in dct:
#                 dct[course] = 1
#             else:
#                 dct[course] += 1
#     print()
#     print(sorted(dct.items(), key=lambda x: x[1], reverse=True))
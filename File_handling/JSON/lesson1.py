import json
from xml.etree.ElementTree import indent

student = {
    "name":'shoha',
    'age':15,
    'descriptionss':'очкнь такая себя',
}
with open('student.json','w',encoding='utf-8') as file:
    json.dump(student,file,ensure_ascii=False,indent=4 )

with open('student.json','r',encoding='utf-8')as file:
    student = json.load(file)
    print(student)



# kop = {
#     "name": "asan",
#     "age": 24,
#     "language": "python"
# }
# with open('data.json','w',encoding='utf-8')as file:
#     json.dump(kop,file,ensure_ascii=False,indent=4)
#
# with open('data.json','r',encoding='utf-8') as file:
#     json.load(file)
# # print(kop)




# maalymay = {
#     "имя": input("введите имя"),
#     "возраст": input("введите возраст"),
#     "город": input("введите ваш город ")
# }
# with open('user.json','w',encoding='utf-8') as file:
#     json.dump(maalymay,file,ensure_ascii=False,indent=4)



joi = {
    "name":"Laptop",
    "price":750,
    "in_stock":"true"
}

# with open('product.json','w',encoding='utf-8') as filee:
#     json.dump(joi,filee,ensure_ascii=False,indent=4)
#
# with open ('product.json','r',encoding='utf-8') as filee:
#     json.load(filee,)
# print(joi)



# lop = {
#     "имя": " aikumush",
#     "возраст": "18",
#     "город": "bishkek"
# }
# with open('file')
#




import turtle

# t = turtle.Turtle()
#
# t.speed(100)
# turtle.bgcolor("black")
# for i in range(240):
#     t.color("cyan")
#     t.circle(i)
#     t.left(5)
# turtle.done()
#
#


















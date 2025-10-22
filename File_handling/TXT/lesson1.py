# goi = open('roi.txt','w',)
# goi.write('asanaliev AIKUMUSH')
# goi.close()
#
# les = open('roi.txt','r')
# print(les.read())
# les.close()


books = []
def books_rois(**kwargs):
    title = input('введите книгу для удале')

print(books_rois(горипортер=1997,алхимик=1988,мастеримаргарита=1967,убить_пересмешника=1960,
                    Три_товарищи=1936,преступление=1866,анна_кареннина=1877,гордость_и_предупреждение=1813,над_пропостью_во_ржи=1951))


def kniga():
    title = input('введите книг для удаления')
    for book in books:
        if book['title'].lower()== title.lower():
            books.remove(book)
            return
print('книга удалено')

def gios():
    bron = input('введите названия или автора кинг')
    found = False
    for book in books:
        if bron.lower()in book['title'].lower()or bron.lower in book['author'].lower():
            print(book)
            found = True
        if not found:
            print('совподения не найдено')



def hi_books():
    if not books:
        print('список пуст')
    else:
        for i,book in enumerate(books, 1):
            print(f'{i},{book}')






def menu():
    while True:
        print('\n1.добовить книгу')
        print("2.удалить книгу")
        print("3.найти книгу")
        print("4.покозать все книгу")
        print("5.выход")

        choice = input("выберите дейстие:")
        if choice == "1":
            books_rois()
        elif choice == "2":
            kniga()
        elif choice == "3":
            gios()
        elif choice == "4":
            hi_books()
        elif choice == "5":
            print('выходт из программы')
            break
        else:
            print("ошибка попробуйте снова")



#
#

# with open('data.txt','r')
# # print(les.read())
# # les.close()

# les = open('data.txt',encoding='UTF=8')
# hi  = len('data.txt')
# print(f'f длина строки {hi}')



# with open('data.txt','r',encoding='utf=8'):
#     num_lines = sum (1 for line in 'data.txt')
#     print(num_lines)


# ppo =  open('data.txt','r')
# joi = [ppo.readline()]
# print(joi)





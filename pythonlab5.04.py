class Book:
    def __init__(self):
        self.__title = ""
        self.__author = ""


    def set_title(self, title):
        self.__title = title

    def set_author(self, author):
        self.__author = author


    def get_title(self):
        return self.__title

    def get_author(self):
        return self.__author


b1 = Book()

b1.set_title("Python Programming")
b1.set_author("John Smith")


print("Book Title:", b1.get_title())
print("Book Author:", b1.get_author())

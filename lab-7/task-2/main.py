from models import Product, Book, Electronics


def main():
    product = Product("Notebook", 5, "ClassMate")
    book = Book("Python Basics", 20, "Penguin", "John Smith", 350)
    electronics = Electronics("Laptop", 1200, "Dell", 2, 65)

    items = [product, book, electronics]

    for item in items:
        print(item)
        print(item.get_info())
        print(item.use())
        print("-" * 40)

    print("Polymorphism:")
    for item in items:
        print(item.use())


if __name__ == "__main__":
    main()
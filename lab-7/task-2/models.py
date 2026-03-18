class Product:
    def __init__(self, name, price, brand):
        self.name = name
        self.price = price
        self.brand = brand

    def get_info(self):
        return f"{self.name} by {self.brand} costs ${self.price}"

    def use(self):
        return f"You use the product: {self.name}"

    def __str__(self):
        return f"Product(name={self.name}, price={self.price}, brand={self.brand})"


class Book(Product):
    def __init__(self, name, price, brand, author, pages):
        super().__init__(name, price, brand)
        self.author = author
        self.pages = pages

    def use(self):
        return f"You read '{self.name}' written by {self.author}"

    def __str__(self):
        return (
            f"Book(name={self.name}, price={self.price}, brand={self.brand}, "
            f"author={self.author}, pages={self.pages})"
        )


class Electronics(Product):
    def __init__(self, name, price, brand, warranty_years, power):
        super().__init__(name, price, brand)
        self.warranty_years = warranty_years
        self.power = power

    def use(self):
        return f"You turn on the {self.name} with power {self.power}W"

    def __str__(self):
        return (
            f"Electronics(name={self.name}, price={self.price}, brand={self.brand}, "
            f"warranty_years={self.warranty_years}, power={self.power})"
        )
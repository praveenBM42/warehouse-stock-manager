products = {}

def add_product(name, qty):
    products[name] = qty

def update_stock(name, qty):
    if name in products:
        products[name] = qty

def get_stock(name):
    return products.get(name)

if __name__ == "__main__":
    add_product("Mouse", 10)
    update_stock("Mouse", 20)

    print("Current Stock:")
    print(products)
from stock import add_product, get_stock

def test_add_product():
    add_product("Laptop", 5)
    assert get_stock("Laptop") == 5
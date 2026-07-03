from products.storage import load_products, save_products

def get_all_products():
    return load_products()

def get_product_by_id(product_id: int):
    products = load_products()
    for p in products:
        if p["id"] == product_id:
            return p
    return None

def create_product(name: str, price: float, category: str):
    products = load_products()
    new_id = max((p["id"] for p in products), default=0) + 1
    product = {"id": new_id, "name": name, "price": price, "category": category}
    products.append(product)
    save_products(products)
    return product

def update_product(product_id: int, name: str = None, price: float = None, category: str = None):
    products = load_products()
    for p in products:
        if p["id"] == product_id:
            if name is not None:
                p["name"] = name
            if price is not None:
                p["price"] = price
            if category is not None:
                p["category"] = category
            save_products(products)
            return p
    return None

def delete_product(product_id: int):
    products = load_products()
    for i, p in enumerate(products):
        if p["id"] == product_id:
            products.pop(i)
            save_products(products)
            return True
    return False
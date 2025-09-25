from user_model.models import Product


# In-memory product list
products = []

def add_product(product: Product):
    products.append(product)
    print(f"✅ Product '{product.name}' added successfully!")

def list_products():
    if not products:
        print("⚠️ No products found.")
    for p in products:
        print(f"ID: {p.id}, Name: {p.name}, Price: {p.price}, In Stock: {p.in_stock}")

def delete_product(product_id: int):
    global products
    products = [p for p in products if p.id != product_id]
    print(f"🗑️ Product with ID {product_id} deleted.")

def update_product(product_id: int, **kwargs):
    for p in products:
        if p.id == product_id:
            if "name" in kwargs:
                p.name = kwargs["name"]
            if "price" in kwargs:
                p.price = kwargs["price"]
            if "in_stock" in kwargs:
                p.in_stock = kwargs["in_stock"]
            print(f"✏️ Product {product_id} updated.")
            return
    print(f"⚠️ Product with ID {product_id} not found.")

def main():
    print("🚀 Hello from pydantic-fastapi TODO App!\n")

    # Add some products
    p1 = Product(id=1, name="Laptop", price=1000.0, in_stock=True)
    p2 = Product(id=2, name="Mouse", price=20.5, in_stock=True)

    add_product(p1)
    add_product(p2)

    print("\n📦 All Products:")
    list_products()

    update_product(2, price=25.0, in_stock=False)
    delete_product(1)

    print("\n📦 Final Products:")
    list_products()

if __name__ == "__main__":
    main()

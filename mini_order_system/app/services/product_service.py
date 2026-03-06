from app.models.product_model import Product
from app.utils.id_generator import generate_id

def create_product(db, name, price, stock_quantity):
    product = Product(
        id=generate_id(),
        name=name,
        price=price,
        stock_quantity=stock_quantity
    )
    db.add(product)
    db.commit()
    db.refresh(product)
    return product

def get_products(db):
    return db.query(Product).all()
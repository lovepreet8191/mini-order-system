from app.models.order_model import Order
from app.models.product_model import Product
from app.models.user_model import User
from app.utils.id_generator import generate_id

def create_order(db, user_id, product_id, quantity):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return {"error": "User not found"}

    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        return {"error": "Product not found"}

    if product.stock_quantity < quantity:
        return {"error": "Not enough stock"}

    total_price = product.price * quantity

    product.stock_quantity -= quantity

    order = Order(
        id=generate_id(),
        user_id=user_id,
        total_amount=total_price
    )

    db.add(order)
    db.commit()
    db.refresh(order)

    return order

def get_orders(db):
    return db.query(Order).all()

def cancel_order(db, order_id):
    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        return {"error": "Order not found"}

    if order.status == "cancelled":
        return {"error": "Already cancelled"}

    order.status = "cancelled"
    db.commit()
    return order
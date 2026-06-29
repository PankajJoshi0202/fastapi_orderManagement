from fastapi import HTTPException

from model.orderItemsModel import OrderItemModel
from model.orderModel import OrderModel
from model.productModel import Products


class OrderItemService:

    def __init__(self, db):
        self.db = db

    def create_order_item(self, item):
        order = (self.db.query(OrderModel).filter(OrderModel.id == item.order_id).first())

        if not order:
            raise HTTPException(status_code=404,detail="Order not found")

        product = (self.db.query(Products).filter(Products.id == item.product_id).first())

        if not product:
            raise HTTPException(status_code=404,detail="Product not found")

        if product.stock_quantity < item.quantity:
            raise HTTPException(status_code=400,detail="Insufficient stock")

        product.stock_quantity -= item.quantity

        new_item = OrderItemModel(
            order_id=item.order_id,
            product_id=item.product_id,
            quantity=item.quantity,
            unit_price=product.price
        )

        self.db.add(new_item)
        self.db.commit()
        self.db.refresh(new_item)

        return new_item

    def get_all_order_items(self):
        return self.db.query(OrderItemModel).all()

    def get_order_item_by_id(self, id: int):
        item = (self.db.query(OrderItemModel).filter(OrderItemModel.id == id).first())

        if not item:
            raise HTTPException(status_code=404,detail="Order Item not found")
        return item

    def delete_order_item(self, id: int):
        item = (self.db.query(OrderItemModel).filter(OrderItemModel.id == id).first())

        if not item:
            raise HTTPException(status_code=404,detail="Order Item not found" )

        self.db.delete(item)
        self.db.commit()

        return item
from fastapi import HTTPException

from model.model import UserModel
from model.orderModel import OrderModel
from model.auditmodel import Audit


class OrderService:

    def __init__(self, db):
        self.db = db

    def create_order(self, order):
        customer = (self.db.query(UserModel).filter(UserModel.id == order.customer_id).first())
        if not customer:
            raise HTTPException(status_code=404,detail="Customer not found")

        new_order = OrderModel(
            customer_id=order.customer_id,
            shipping_address=order.shipping_address,
            total_amount=order.total_amount
        )

        self.db.add(new_order)
        self.db.commit()
        self.db.refresh(new_order)

        return new_order

    def update_order_status(self, id, data):
        order = (self.db.query(OrderModel).filter(OrderModel.id == id).first())

        if not order:
            raise HTTPException(status_code=404,detail="Order not found")

        allowed_transitions = {
            "CREATED": ["PROCESSED"],
            "PROCESSED": ["SHIPPED"],
            "SHIPPED": ["DELIVERED"],
            "DELIVERED": []
        }

        new_status = data.status.value
        old_status = order.status

        if new_status not in allowed_transitions.get(order.status, []):
            raise HTTPException(status_code=400,detail=f"Cannot move from {order.status} to {new_status}")

        audit_log = Audit(
            entity_id=order.id,
            old_data=old_status,
            new_data=new_status
        )

        order.status = new_status

        self.db.add(audit_log)
        self.db.commit()
        self.db.refresh(order)

        return {"message": "Status Updated", "status": order.status}

    def get_all_orders(self):
        return self.db.query(OrderModel).all()

    def get_order_by_id(self, id: int):
        order = (self.db.query(OrderModel).filter(OrderModel.id == id).first())

        if not order:
            raise HTTPException( status_code=404,detail="Order not found")

        return order
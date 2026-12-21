import os

from flask_restful import Resource

import utils.messages as messages
from utils.storage import load_json, save_json
from utils.validation import get_json_object, is_valid_id, locked, paginate


class OrdersResource(Resource):
    def __init__(self, orders, data_dir, lock):
        self.orders = orders
        self.lock = lock
        self.path = os.path.join(data_dir, "orders.json")

    def _save(self):
        save_json(self.path, [o["data"] for o in self.orders.list_all()])

    @locked
    def post(self):
        data = get_json_object()
        if data is None:
            return messages.ERROR_INVALID_JSON
        if not is_valid_id(data.get("id")) or "products" not in data:
            return messages.ERROR_MISSING_DATA
        if self.orders.find(data["id"]) is not None:
            return messages.ERROR_ORDER_EXISTS
        self.orders.add_new_node(data["id"], data)
        self._save()
        return messages.SUCCESS_ORDER_ADDED

    def get(self, id=None):
        if id is None:
            page, error = paginate(self.orders.list_all())
            return error or (page, 200)
        order = self.orders.find(id)
        return (order, 200) if order is not None else messages.ERROR_ORDER_NOT_FOUND

    @locked
    def put(self, id):
        data = get_json_object()
        if data is None:
            return messages.ERROR_INVALID_JSON
        if self.orders.find(id) is None:
            return messages.ERROR_ORDER_NOT_FOUND
        if data.setdefault("id", id) != id:
            return messages.ERROR_ID_MISMATCH
        self.orders.update(id, data)  # keeps arrival order
        self._save()
        return messages.SUCCESS_ORDER_UPDATED

    @locked
    def delete(self, id):
        if not self.orders.delete(id):
            return messages.ERROR_ORDER_NOT_FOUND
        self._save()
        return messages.SUCCESS_ORDER_DELETED


def load_orders(orders, data_dir):
    for order in load_json(os.path.join(data_dir, "orders.json")):
        orders.add_new_node(order["id"], order)

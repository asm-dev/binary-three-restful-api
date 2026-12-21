import os

from flask_restful import Resource

import utils.messages as messages
from utils.storage import load_json, save_json
from utils.validation import get_json_object, is_valid_id


class ProductResource(Resource):
    def __init__(self, bst, data_dir):
        self.bst = bst
        self.path = os.path.join(data_dir, "products.json")

    def _save(self):
        save_json(self.path, self.bst.to_list())

    def post(self):
        data = get_json_object()
        if data is None:
            return messages.ERROR_INVALID_JSON
        if not is_valid_id(data.get("id")) or "name" not in data:
            return messages.ERROR_MISSING_DATA
        if self.bst.search(data["id"]) is not None:
            return messages.ERROR_PRODUCT_EXISTS
        self.bst.insert(data["id"], data)
        self._save()
        return messages.SUCCESS_PRODUCT_ADDED

    def get(self, id=None):
        if id is None:
            return self.bst.to_list(), 200
        product = self.bst.search(id)
        return (product, 200) if product is not None else messages.ERROR_PRODUCT_NOT_FOUND

    def put(self, id):
        data = get_json_object()
        if data is None:
            return messages.ERROR_INVALID_JSON
        if self.bst.search(id) is None:
            return messages.ERROR_PRODUCT_NOT_FOUND
        if data.setdefault("id", id) != id:
            return messages.ERROR_ID_MISMATCH
        self.bst.delete(id)
        self.bst.insert(id, data)
        self._save()
        return messages.SUCCESS_PRODUCT_UPDATED

    def delete(self, id):
        if self.bst.search(id) is None:
            return messages.ERROR_PRODUCT_NOT_FOUND
        self.bst.delete(id)
        self._save()
        return messages.SUCCESS_PRODUCT_DELETED


def load_products(bst, data_dir):
    for product in load_json(os.path.join(data_dir, "products.json")):
        bst.insert(product["id"], product)

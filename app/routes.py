import os
import threading

from flask import Flask
from flask_restful import Api

from models import BinarySearchTree, LinkedList
from resources import OrdersResource, ProductResource, load_orders, load_products

DEFAULT_DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")


def create_app(data_dir=None):
    """Application factory. Each app gets its own stores, loaded from `data_dir`."""
    data_dir = data_dir or os.environ.get("DATA_DIR", DEFAULT_DATA_DIR)
    app = Flask(__name__)
    api = Api(app)

    lock = threading.Lock()
    bst, orders = BinarySearchTree(), LinkedList()
    load_products(bst, data_dir)
    load_orders(orders, data_dir)

    api.add_resource(ProductResource, "/products", "/products/<int:id>",
                     resource_class_kwargs={"bst": bst, "data_dir": data_dir, "lock": lock})
    api.add_resource(OrdersResource, "/orders", "/orders/<int:id>",
                     resource_class_kwargs={"orders": orders, "data_dir": data_dir, "lock": lock})
    return app

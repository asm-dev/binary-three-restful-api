ERROR_PRODUCT_NOT_FOUND = {"error": "Producto no encontrado"}, 404
ERROR_ORDER_NOT_FOUND = {"error": "Pedido no encontrado"}, 404
ERROR_MISSING_DATA = {"error": "Faltan datos"}, 400

SUCCESS_PRODUCT_ADDED = {"mensaje": "Producto agregado"}, 201
SUCCESS_PRODUCT_UPDATED = {"mensaje": "Producto actualizado"}, 200
SUCCESS_PRODUCT_DELETED = {"mensaje": "Producto eliminado"}, 200

SUCCESS_ORDER_ADDED = {"mensaje": "Pedido agregado"}, 201
SUCCESS_ORDER_UPDATED = {"mensaje": "Pedido actualizado"}, 200
SUCCESS_ORDER_DELETED = {"mensaje": "Pedido eliminado"}, 200

ERROR_INVALID_JSON = {"error": "El cuerpo debe ser un objeto JSON válido"}, 400
ERROR_ID_MISMATCH = {"error": "El id del cuerpo no coincide con el de la URL"}, 400
ERROR_PRODUCT_EXISTS = {"error": "El producto ya existe"}, 409
ERROR_ORDER_EXISTS = {"error": "El pedido ya existe"}, 409
ERROR_INVALID_PAGINATION = {"error": "limit y offset deben ser enteros no negativos"}, 400

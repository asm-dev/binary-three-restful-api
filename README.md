# RESTful API for managing a store's data

This application enables digital management of a shop's _store_. The system uses a RESTful API built with **Flask** to handle the data, which is managed with the help of a binary search tree, a linked list and serialization techniques. Data persistence is ensured by saving it to a JSON file.

The project follows clean code principles. That is: readability, simplicity, modularity, clear and consistent naming, among others.

&nbsp;

## Installation and execution

1. **Clone** this repository to your local machine
2. Create a **virtual environment**. I recommend using Anaconda

```
conda create -n tienda-api python=3.10
conda activate tienda-api
```

3. Install the **dependencies**. There aren't many, but they are necessary, `pip install -r requirements.txt`
4. Run the API with `python -m app.app` or `python app/app.py`. The API will be available at `http://127.0.0.1:5000/`

Alternatively, you can create a **Docker** container to run the application:

```
docker build -t tienda-online-app .
docker run -d -p 5000:5000 --name online-shop-container tienda-online-app
````

&nbsp;

## Available endpoints
> This is a **RESTful** architecture API, so all **CRUD operations** (Create, Read, Update and Delete) are available.

#### Products (BST)
| Method | Endpoint           | Description                       |
|--------|--------------------|-----------------------------------|
| GET    | `/products`        | List all products 🤖             |
| POST   | `/products`        | Add a product                    |
| GET    | `/products/<id>`   | Get a product by ID              |
| PUT    | `/products/<id>`   | Update a product by ID           |
| DELETE | `/products/<id>`   | Delete a product by ID           |

#### Orders (Linked List)
| Method | Endpoint       | Description                          |
|--------|---------------|--------------------------------------|
| POST   | `/orders`      | Create a new order                  |
| GET    | `/orders/<id>` | Get an order by ID                  |
| PUT    | `/orders/<id>` | Update an existing order            |
| DELETE | `/orders/<id>` | Delete an order                     |
| GET    | `/orders`      | List all orders                     |


&nbsp;

## Development decisions

### **Why Flask?**
I chose Flask for this project because of its simplicity and flexibility. Unlike Django, which is heavier and more structured, Flask allows full control over the architecture, which is ideal for smaller projects or when a customized approach is wanted without the restrictions of a larger framework. Compared with FastAPI, which is faster and optimized for asynchronous applications, Flask remains suitable for APIs that do not require ultra-high performance or complex concurrency

### **Using a Binary Search Tree (BST) for product management**
- Allows efficient searches in **O(log n)** on average.
- Optimizes the management of large volumes of products.

If you want to better understand how it works, you can try it on its own:

```
bst = BinarySearchTree()

bst.insert(10, "Producto A")
bst.insert(30, "Producto A")
bst.insert(2, "Producto A")
bst.insert(14, "Producto A")

bst.print_tree()

print("Buscar clave 10:", bst.search(10))
print("Buscar clave 100:", bst.search(100))
print("Buscar clave 2:", bst.search(2))
````

### **Using a Linked List for orders**
- Makes it very easy and fast to add and remove orders since there is no need to resize structures.
- *Linked lists* fit well in systems where orders are handled in **order of arrival**, as in the case at hand: an online store.

&nbsp;

## Usage tests

Besides testing the API with automated tests (`pytest`, see the [AI-assisted section](#ai-assisted-improvements) below), I have run several usage tests using Postman and Bruno.

Test | Screenshot
:------:|:-------:
*We add an order* | ![image](https://github.com/user-attachments/assets/f2ae755b-4796-4353-96e6-e2a375e2f8ab)
*We delete a product* | ![image](https://github.com/user-attachments/assets/e55e30d5-a24e-4916-a93e-77da4324f904)
*We show all orders* | ![image](https://github.com/user-attachments/assets/ade35ced-2115-43dd-a573-c764e6898aa8)


&nbsp;

## AI-assisted improvements

> Everything above this section was written by hand (it's what makes this project mine). This section, and the changes it describes, were made later in a pull request with the help of an AI assistant (Claude Code). Things it added to the endpoint tables above are marked with 🤖. I kept the original code style, the Spanish API messages and the two core ideas (BST for products, linked list for orders) untouched on purpose.

### What changed
- **Bugs fixed**
  - Posting an existing ID crashed with a `500`; now it's `409 Conflict`. Invalid or non-object JSON now gives `400` instead of crashing.
  - Orders were saved in a wrapped format that didn't load back correctly, and the JSON files were written to wherever you ran the app from. They now live in `data/` and are written atomically.
  - In Docker the app listened on `127.0.0.1` only, so the published port didn't work. It now binds to `0.0.0.0` there.
  - `bst.print_tree()` was used in the README example above but didn't exist. It does now.
- **Data structures**
  - BST insert/search/traversal are iterative, so inserting sorted IDs (a degenerate, list-shaped tree) no longer hits Python's recursion limit.
  - New BST helpers: `len()`, `in`, `height()` (handy to see how unbalanced the tree gets) and `print_tree()`.
  - Linked list keeps a tail pointer, so adding an order is O(1) instead of walking the whole list. It also got `len()`, iteration and an in-place `update()`, so a `PUT` keeps the order's position.
- **API**
  - `GET /products` lists all products sorted by ID. Both list endpoints accept `?limit=` and `?offset=`.
  - On `PUT`, `id` can be omitted from the body; if present it must match the URL.
  - Writes are serialised with a lock, because Flask's dev server is threaded.
- **Tooling**
  - The app is created through `create_app(data_dir=...)` with no module-level globals, which makes it testable.
  - New `tests/` suite (18 tests) using Flask's test client and a temporary data dir: no running server needed, and your real data is never touched. A GitHub Actions workflow runs it on every push/PR.
  - Dockerfile uses `python:3.12-slim` with dependency layer caching. Debug mode is off by default.

### Running the tests
```
pip install -r requirements-dev.txt
pytest
```

### Configuration
Environment variables, all optional:

| Variable      | Default       | Description                                        |
|---------------|---------------|----------------------------------------------------|
| `HOST`        | `127.0.0.1`   | Interface to bind (`0.0.0.0` in Docker)            |
| `PORT`        | `5000`        | Port to listen on                                  |
| `FLASK_DEBUG` | `0`           | `1` enables Flask debug mode                       |
| `DATA_DIR`    | `./data`      | Where `products.json` / `orders.json` are stored   |

To keep data between container runs: `docker run -v "$(pwd)/data:/app/data" ...`

### Request rules
- `POST` needs an integer `id` plus `name` (products) or `products` (orders), otherwise `400`.
- Unknown IDs give `404`; duplicates give `409`.
- Example: `curl -X POST localhost:5000/products -H 'Content-Type: application/json' -d '{"id": 4, "name": "Monitor", "price": 199}'`

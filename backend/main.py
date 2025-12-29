from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from config import session , engine
import config_models 
from sqlalchemy.orm import Session

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["http://localhost:3000"],
    allow_methods = ['*']
)

config_models.Base.metadata.create_all(bind = engine)

@app.get("/")
def greet():
    return "Welcome to Telusko Trac"

products = [
   Product(id = 1, name = "Mobile", description = "Vivo", price = 40000, quantity = 10),
   Product(id = 2, name = "Laptop", description = "Gaming", price = 95000, quantity = 6),
   Product(id = 3, name = "Ipad", description = "Apple", price = 80000, quantity = 8),
   Product(id = 4, name = "Watch", description = "Titan", price = 50000, quantity = 5)
]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = session()
    count = db.query(config_models.Product).count()

    if count == 0 :
        for product in products:
            db.add(config_models.Product(**product.model_dump()))
        db.commit()
init_db()

# before

# @app.get("/products")
# def get_all_products(db: Session = Depends(get_db)):
#     return products

# after

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(config_models.Product).all()
    return db_products

# before

# @app.get("/product/{id}")
# def get_product_by_id(id: int):
#     for product in products:
#         if product.id == id:
#             return product
#     return "product not found"

# after

@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    db_product = db.query(config_models.Product).filter(config_models.Product.id == id).first()
    if db_product:
        return db_product
    return "product not found"

# before

# @app.post("/product")
# def add_product(product: Product):
#     products.append(product)
#     return product

# after
@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):
    db.add(config_models.Product(**product.model_dump()))
    db.commit()
    return product

# before

# @app.put("/product")
# def update_product(id : int , product : Product):
#     for i in range (len(products)):
#         if products[i].id == id:
#             products[i] = product
#             return "Product added successfully"
#     return "No Product found "

# after

@app.put("/products/{id}")
def update_product(id : int , product : Product, db: Session = Depends(get_db)):
    db_product = db.query(config_models.Product).filter(config_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.id = product.id
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "Product updated"
    else:
        return "No product found"

# before

# @app.delete("/product")
# def delete_product(id : int):
#     for i in range (len(products)):
#         if products[i].id == id:
#             del products[i]
#             return "Product Deleted"
#     return "Product not found"       

# after
@app.delete("/products/{id}")
def delete_product(id : int, db: Session = Depends(get_db)):
    db_product = db.query(config_models.Product).filter(config_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
    else:
        return "Product not found"

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database_config import session, engine
import database_models
from sqlalchemy.orm import Session

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["http://localhost:3000"],
    allow_methods = ["*"]
)

database_models.Base.metadata.create_all(bind=engine)

products = [
    Product(id=1, name="phone", description="budget phone", price=99.99, quantity=10),
    Product(id=2, name="laptop", description="gaming laptop", price=999.99, quantity=7),
    Product(id=3, name="tablet", description="10 inch tablet", price=19.99, quantity=5),
    Product(id=4, name="monitor", description="4K monitor", price=299.99, quantity=3)
]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = session()
    print('Entered Init DB')
    count = db.query(database_models.Product).count

    if count == 0:
        print('Entered if')
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        db.commit()
        print("Products Created")
    
    print('Exit')
    

init_db()


@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    
    db_products = db.query(database_models.Product).all()

    return db_products

@app.get("/product/{product_id}")
def get_product_by_id(product_id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == product_id).first()
    if db_product:
        return db_product
    return {"error": "Product not found"}

@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{product_id}")
def update_product(product_id: int, product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == product_id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return {"message": "Product Updated"}
    else:
        return "No Product Found"

@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == product_id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return {"message": "Product Deleted"}
    else:
        return {"message": "Product not Found"}

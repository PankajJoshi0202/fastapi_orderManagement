# from fastapi import APIRouter, Depends, HTTPException, Query
# from sqlalchemy.orm import Session
# from database import get_db
# from schema.productsPydantic import CreateProduct, ResponseProduct
# from model.productModel import Products as ModelProduct
# from users.dependencies import get_current_user
# from users.role_checker import admin_only

# route = APIRouter(prefix="/products",tags=["Products"])

# @route.post("/addProduct/", response_model=ResponseProduct)
# def addData(product: CreateProduct,db: Session = Depends(get_db),current_user=Depends(admin_only)):
#     new_product = ModelProduct(**product.model_dump())
#     db.add(new_product)
#     db.commit()
#     db.refresh(new_product)
#     return new_product



# @route.get("/getAllProduct/", response_model=list[ResponseProduct])
# def getAllProduct(db: Session = Depends(get_db),current_user=Depends(get_current_user),
#                   offset: int = Query(default=0, ge=0),
#                   limit: int = Query(default=10, ge=1, le=100)):
#     return db.query(ModelProduct).offset(offset).limit(limit).all()


# @route.get("/getproductbyid/{id}", response_model=ResponseProduct)
# def getProductById(id: int,db: Session = Depends(get_db),current_user=Depends(get_current_user)):
#     product = db.query(ModelProduct).filter(ModelProduct.id == id).first()
#     if not product:
#         raise HTTPException(status_code=404,detail="Product not found")
#     return product



# @route.put("/updateProduct/{id}", response_model=ResponseProduct)
# def updateProduct(id: int,product_data: CreateProduct,db: Session = Depends(get_db),current_user=Depends(admin_only)):
#     product = db.query(ModelProduct).filter(ModelProduct.id == id).first()

#     if not product:
#         raise HTTPException(status_code=404,detail="Product not found")
#     product.name = product_data.name
#     product.description = product_data.description
#     product.price = product_data.price
#     product.stock_quantity = product_data.stock_quantity
#     db.commit()
#     db.refresh(product)
#     return product



# @route.delete("/deleteproductbyid/{id}", response_model=ResponseProduct)
# def deleteProductbyid(id: int,db: Session = Depends(get_db),current_user=Depends(admin_only)):
#     product = db.query(ModelProduct).filter(ModelProduct.id == id).first()

#     if not product:
#         raise HTTPException(status_code=404,detail="Product not found")

#     db.delete(product)
#     db.commit()

#     return product

from fastapi import HTTPException

from model.productModel import Products as ModelProduct


class ProductService:

    def __init__(self, db):
        self.db = db

    def add_product(self, product):
        new_product = ModelProduct(**product.model_dump())
        self.db.add(new_product)
        self.db.commit()
        self.db.refresh(new_product)

        return new_product

    def get_all_products(self, offset: int = 0, limit: int = 10):
        return (self.db.query(ModelProduct).offset(offset).limit(limit).all())

    def get_product_by_id(self, id: int):
        product = (self.db.query(ModelProduct).filter(ModelProduct.id == id).first())

        if not product:
            raise HTTPException( status_code=404,detail="Product not found")

        return product

    def update_product(self, id: int, product_data):
        product = (self.db.query(ModelProduct).filter(ModelProduct.id == id).first())

        if not product:
            raise HTTPException(status_code=404,detail="Product not found")

        product.name = product_data.name
        product.description = product_data.description
        product.price = product_data.price
        product.stock_quantity = product_data.stock_quantity

        self.db.commit()
        self.db.refresh(product)

        return product

    def delete_product(self, id: int):
        product = (self.db.query(ModelProduct).filter(ModelProduct.id == id).first())

        if not product:
            raise HTTPException(status_code=404,detail="Product not found")

        self.db.delete(product)
        self.db.commit()

        return product
       
       
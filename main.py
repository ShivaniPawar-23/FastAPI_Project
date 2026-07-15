from fastapi import FastAPI
from enum import Enum

app = FastAPI()

class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"

#PATH PARAMETERS
@app.get("/")
async def root():
    return {"message": "Hello World"}


#@app.get("/items/{item_id}")
#async def read_item(item_id):
   # return {"item_id" : item_id}


#path parameters with types

@app.get("/item/{item_id}")
async def read_item(item_id: int):
     return {"item_id": item_id}
         

@app.get("/users/me")
async def read_user_me():
    return {"user_id": "the current user"}

@app.get("/users/{user_id}")
async def read_user(user_id: int):
    return {"user_id": user_id}


@app.get("/friends")
async def get_friend():
    return ['Shivani', 'priya', 'sneha', 'sakshi']


@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    if model_name is ModelName.alexnet:
        return {"model_name": model_name, "message": "Deep Learning FTW!"}
    
    if model_name.value == "lenet":
       return {"model_name": model_name, "message": "LeCNN all the images"}
    
    return {"model_name": model_name, "message": "Have some residuals"}


#QUERY PARAMETERS

fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]

@app.get("/items/")
async def read_item(skip: int = 0, limit: int = 10):
    return fake_items_db[skip : skip + limit]



# @app.get("/items/{item_id}")
# async def read_item(item_id: str, q: str| None = None):
#     if q:
#         return {"item_id": item_id, "q": q}
#     return {"items_id": item_id}



# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/items/{item_id}")
# async def read_item(item_id: str, q: str | None = None, short: bool = False):
#     item = {"item_id": item_id}
#     if q:
#         item.update({"q": q})
#     if not short:
#         item.update(
#                     {"description": "This is an amazing item that has a long description"}

#              )
#     return item



from fastapi import FastAPI

app = FastAPI()

@app.get("/users/{user_id}/items/{item_id}")
async def read_user_item(user_id: int, item_id: str, q:str | None = None, short: bool = False):
    item = {"item_id": item_id, "owner_id": user_id}
    if q:
        item.update({"q": q})
    if not short:
        item.update(
                    {"description": "This is an amazing item that has a long description"}
        )
    return item


from fastapi import FastAPI

app = FastAPI()

@app.get("/items/{item_id}")
async def read_user_item(item_id: str, needy: str):
    item = {"item_id": item_id, "needy": needy}
    return item



from fastapi import FastAPI
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None

     
app = FastAPI()


# @app.post("/items/")
# async def create_item(item: Item):
#     return item


@app.post("/items/")
async def create_item(item: Item):
    item_dict = item.model_dump()
    if item.tax is not None:
        price_with_tax = item.price + item.tax
        item_dict.update({"price_with_tax": price_with_tax})
        return item_dict
    


@app.post("/api/") 
async def create_api():
    return {"message": "Hello!"}
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List




app = FastAPI()




items = []
current_id = 1

class User(BaseModel):
    name: str
    email: str


class UserResponse(User):
    id: int


class Item(BaseModel):
    title: str
    description: str




class ItemResponse(Item):
    id: int




@app.get("/")
def root():
    return {"message": "Success:API running"}




@app.get("/health")
def health_check():
    return {"status": "OK"}




#create/insert an item into the list
@app.post("/items", response_model=ItemResponse, status_code=201)
def create_item(item: Item):
    global current_id
    new_item = {
        "id": current_id,
        "title": item.title,
        "description": item.description,
    }
    items.append(new_item)
    current_id += 1
    return new_item




# READ ALL
@app.get("/items", response_model=List[ItemResponse])
def get_items():
    return items




# READ ONE
@app.get("/items/{item_id}", response_model=ItemResponse)
def get_item(item_id: int):
    for item in items:
        if item["id"] == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")




# UPDATE
@app.put("/items/{item_id}", response_model=ItemResponse)
def update_item(item_id: int, updated_item: Item):
    for item in items:
        if item["id"] == item_id:
            item["title"] = updated_item.title
            item["description"] = updated_item.description
            return item
    raise HTTPException(status_code=404, detail="Item not found")


# DELETE
@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    for index, item in enumerate(items):
        if item["id"] == item_id:
            items.pop(index)
            return
    raise HTTPException(status_code=404, detail="Item not found")




@app.post("/users", response_model=UserResponse, status_code=201)
def create_user(user: User):
    global current_user_id
    new_user = {
        "id": current_user_id,
        "name": user.name,
        "email": user.email,
    }
    users.append(new_user)
    current_user_id += 1
    return new_user
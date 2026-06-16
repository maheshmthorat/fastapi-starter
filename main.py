from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()


class Item(BaseModel):
    text: str = None
    is_done: bool = False


items = []


@app.get("/items")
def list_items(limit: int = 10):
    return items[0:limit]


@app.post("/create-item", response_model=Item)
def create_item(item: Item):
    items.append(item)
    return items


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int) -> Item:
    if item_id < len(items):
        return items[item_id]
    else:
        raise HTTPException(status_code=404, detail=f"Item {item_id} not found")


@app.get("/search-items", response_model=List[Item])
def search_items(q: str):
    results = []

    for item in items:
        if item.text and q.lower() in item.text.lower():
            results.append(item)

    if results:
        return results
    else:
        raise HTTPException(
            status_code=404, detail=f"No results found with search : {q}"
        )


@app.delete("/delete-item/{text}", response_model=List[Item])
def delete_item(text: str):
    global items

    filtered_items = [item for item in items if item.text != text]

    if len(filtered_items) == len(items):
        raise HTTPException(status_code=404, detail="Item not found")

    items = filtered_items
    return items

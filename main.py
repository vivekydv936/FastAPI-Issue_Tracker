from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.issues import router as issues_router
from app.middleware.timer import timing_middleware

app = FastAPI(
    title="Issue Tracker API",
    version="0.1.0",
    description="A mini production-style API built with FastAPI",
)

app.middleware("http")(timing_middleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  #
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/v1/health")
def health_check():
    return {"status": "ok"}


app.include_router(issues_router) 







# @app.get("/health")
# def health():
#     return{"status ":"ok"}

# items = [{"id": "1", "name": "item1"}, {"id": "2", "name": "item2"}, {"id": "3", "name": "item3"}]

# # to get all items
# @app.get("/items")
# def read_items():
#     return items


# # to get an item by id
# @app.get("/items/{item_id}")
# def read_item(item_id):
#     for item in items:
#         if item["id"] == str(item_id):
#             return item
#     return {"error": "Item not found"}



# # to add an item
# @app.post("/add_item")
# def create_item(item: dict):
#     items.append(item)
#     return item


# # to delete an item by id
# @app.delete("/delete_item/{item_id}")
# def delete_item(item_id):
#     for item in items:
#         if item["id"] == str(item_id):
#             items.remove(item)
#             return {"message": "Item deleted"}
#     return {"error": "Item not found"}


# # to clean items with missing id or name
# @app.delete("/clean_items")
# def clean_items():
#     global items
#     items = [item for item in items if "id" in item and "name" in item]
#     return {"message": "Invalid items removed", "items": items}
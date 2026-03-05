from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "안녕"}

@app.get("/items/{item_id}")
def datalogic(item_id: int):
    return {"item_nuber": item_id, "message": "성공!"}
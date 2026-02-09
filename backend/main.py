from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "News Intelligence Platform is running 🚀"}

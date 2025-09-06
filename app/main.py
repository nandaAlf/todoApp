from fastapi import FastAPI

app = FastAPI(title="TODO API")

@app.get("/")
def root():
    return {"message": "Bienvenido a la API de TODOs"}

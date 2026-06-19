from fastapi import FastAPI
from app.items.router import router as items_router

app = FastAPI()

# Incluimos el router de items de forma limpia
app.include_router(items_router)
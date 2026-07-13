from fastapi import FastAPI
from database import engine, Base
from routers import product as product_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Product Management API")

app.include_router(product_router.router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
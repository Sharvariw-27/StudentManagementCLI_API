from fastapi import FastAPI

from users.main import users_router
from products.main import products_router
from auth.main import auth_router

app = FastAPI()

app.include_router(users_router, tags=["users"])
app.include_router(products_router, tags=["products"])
app.include_router(auth_router, tags=["auth"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
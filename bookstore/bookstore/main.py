from fastapi import FastAPI
from bookstore.router.user import router


app = FastAPI()
app.include_router(router)




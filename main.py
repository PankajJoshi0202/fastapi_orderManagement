from fastapi import FastAPI, Request
from database import Base, engine, SessionLocal
from route.userRouter import route as user_router
from route.loginRoute import route as login_router
from route.productRoute import route as product_router
from route.orderRoute import route as order_router
from route.orderItemRoute import route as order_Items
from model.requestLogModel import RequestLog
from http import HTTPStatus

Base.metadata.create_all(bind=engine)

print(Base.metadata.tables.keys())

app = FastAPI()


@app.middleware("http")
async def log_requests(request: Request, call_next):
    response = await call_next(request)
    db = SessionLocal()
    try:
        log = RequestLog(
            method=request.method,
            endpoint=request.url.path,
            status_code=response.status_code,
            status_message=HTTPStatus(response.status_code).phrase
        )
        db.add(log)
        db.commit()
    finally:
        db.close()
    return response


app.include_router(user_router)
app.include_router(login_router)
app.include_router(product_router)
app.include_router(order_router)
app.include_router(order_Items)
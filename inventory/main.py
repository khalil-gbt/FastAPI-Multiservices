import os

from fastapi import FastAPI
from redis_om import HashModel, get_redis_connection, Migrator
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "http://localhost:3001", "http://127.0.0.1:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

redis = get_redis_connection(
    host=os.getenv("REDIS_HOST", "redis-10260.c277.us-east-1-3.ec2.cloud.redislabs.com"),
    port=int(os.getenv("REDIS_PORT", "10260")),
    username=os.getenv("REDIS_USERNAME", "default"),
    password=os.getenv("REDIS_PASSWORD", "rgBFxF7atJYcMCZZqGrtwtrkjBUjMv0B"),
    decode_responses=True,
)

class Product(HashModel, index=True):
    name: str
    price: float
    quantity: int

    class Meta:
        database = redis

Migrator().run()
        
@app.get("/products")
def all():
    return [format(pk) for pk in Product.all_pks()]

def format(pk: str):
   product = Product.get(pk)
   return {
    "id": product.pk,
    "name": product.name,
    "price": product.price,
    "quantity": product.quantity
   }


@app.post("/products")
async def create(product: Product):
    return product.save()


@app.get("/products/{pk}")
def get(pk: str):
    return Product.get(pk)

@app.delete("/products/{pk}")
def delete(pk: str):
    return Product.delete(pk)



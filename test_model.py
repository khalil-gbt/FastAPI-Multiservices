import os
from redis_om import HashModel, get_redis_connection, Migrator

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

print(list(Product.all_pks()))

import redis

try:
    r = redis.Redis(
        host='redis-10260.c277.us-east-1-3.ec2.cloud.redislabs.com',
        port=10260,
        decode_responses=True,
        username="default",
        password="rgBFxF7atJYcMCZZqGrtwtrkjBUjMv0B",
    )

    success = r.set('foo', 'bar')
    print(f"Set success: {success}")

    result = r.get('foo')
    print(f"Get result: {result}")
except Exception as e:
    print(f"Error: {e}")

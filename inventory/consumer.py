import time
from main import redis, Product
key = 'order_completed'
group = 'inventory-group'

try: 
    redis.xgroup_create(key, group)
except:
    print('Group already exists')

while True:
    try:
        results = redis.xread(streams={key: '>'}, block=0)

        if results:
            for stream, messages in results:
                for message_id, obj in messages:
                    print(f"Processing order for product: {obj['product_id']}")
                    product = Product.get(obj['product_id'])
                    if product:
                        old_qty = product.quantity
                        product.quantity = product.quantity - int(obj['quantity'])
                        product.save()
                        print(f"Updated {product.name} stock: {old_qty} -> {product.quantity}")
                    else:
                        print(f"Product {obj['product_id']} not found! Issuing refund.")
                        redis.xadd('refund_order', obj, '*')
    except Exception as e:
        print(str(e))
    time.sleep(1)

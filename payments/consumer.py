import time
from main import redis, Order
key = 'refund_order'
group = 'payments-group'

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
                    print(f"Processing refund for order: {obj['pk']}")
                    order = Order.get(obj['pk'])
                    if order:
                        order.status = 'refunded'
                        order.save()
                        print(f"Order {obj['pk']} status updated to: refunded")
    except Exception as e:
        print(str(e))
    time.sleep(1)

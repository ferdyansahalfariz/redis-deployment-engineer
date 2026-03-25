import redis
import time

source = redis.Redis(
    host='172.16.22.21',
    port=10000,
    decode_responses=True,
    socket_connect_timeout=5
)

replica = redis.Redis(
    host='172.16.22.22',
    port=11000,
    decode_responses=True,
    socket_connect_timeout=5
)

print("Source:", source.ping())
print("Replica:", replica.ping())

source.flushdb()

for i in range(1, 101):
    source.set(str(i), i)

time.sleep(3)

for i in range(100, 0, -1):
    print(replica.get(str(i)))
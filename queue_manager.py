import redis
import json

r = redis.Redis(host='localhost', port=6379, decode_responses=True)

def push_task(queue, data):
    r.rpush(queue, json.dumps(data))

def pop_task(queue):
    _, data = r.blpop(queue)
    return json.loads(data)

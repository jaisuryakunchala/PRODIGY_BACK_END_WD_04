import redis
import json

try:
    redis_client = redis.Redis(
        host="127.0.0.1",
        port=6379,
        db=0,
        decode_responses=True
    )
    redis_client.ping()
    REDIS_AVAILABLE = True
except:
    REDIS_AVAILABLE = False


def set_cache(key, value, expire=60):
    if REDIS_AVAILABLE:
        redis_client.set(key, json.dumps(value), ex=expire)

def get_cache(key):
    if REDIS_AVAILABLE:
        data = redis_client.get(key)
        return json.loads(data) if data else None
    return None

def delete_cache(key):
    if REDIS_AVAILABLE:
        redis_client.delete(key)

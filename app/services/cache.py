import redis
import os
import json

redis_client = redis.Redis.from_url(os.getenv("REDIS_URL"), decode_responses=True)

def get_cache(key: str):
    data = redis_client.get(key)
    return json.loads(data) if data else None


def set_cache(key: str, value, expire: int = 60):
    redis_client.setex(key, expire, json.dumps(value))
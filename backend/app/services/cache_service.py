import hashlib

from redis import Redis, RedisError

redis = Redis(host="127.0.0.1", port=6380, decode_responses=True)


def make_key(name: str, *parts: str) -> str:
    text = "|".join(parts)
    return f"{name}:{hashlib.sha256(text.encode()).hexdigest()}"


def get(key: str) -> str | None:
    try:
        return redis.get(key)
    except RedisError:
        return None  # the app still works without the cache, only slower


def save(key: str, value: str, seconds: int) -> None:
    try:
        redis.set(key, value, ex=seconds)
    except RedisError:
        pass
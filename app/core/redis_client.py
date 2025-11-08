import redis
from .config import settings
import json
from typing import Optional, Any

redis_client = redis.from_url(settings.REDIS_URL, decode_responses=True)


def get_cache(key: str) -> Optional[Any]:
    """Get value from Redis cache"""
    try:
        value = redis_client.get(key)
        if value:
            return json.loads(value)
        return None
    except Exception as e:
        print(f"Redis get error: {e}")
        return None


def set_cache(key: str, value: Any, expire: int = 300) -> bool:
    """Set value in Redis cache with expiration (default 5 minutes)"""
    try:
        redis_client.setex(key, expire, json.dumps(value))
        return True
    except Exception as e:
        print(f"Redis set error: {e}")
        return False


def delete_cache(key: str) -> bool:
    """Delete key from Redis cache"""
    try:
        redis_client.delete(key)
        return True
    except Exception as e:
        print(f"Redis delete error: {e}")
        return False


def delete_pattern(pattern: str) -> bool:
    """Delete all keys matching pattern"""
    try:
        keys = redis_client.keys(pattern)
        if keys:
            redis_client.delete(*keys)
        return True
    except Exception as e:
        print(f"Redis delete pattern error: {e}")
        return False

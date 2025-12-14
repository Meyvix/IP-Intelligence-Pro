"""
Simple caching decorator
"""

import time
from functools import wraps
from typing import Callable, Any


# Simple in-memory cache
_cache = {}


def cache_result(ttl: int = 3600) -> Callable:
    """
    Cache function results
    
    Args:
        ttl: Time to live in seconds
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            # Create cache key
            cache_key = f"{func.__name__}:{str(args)}:{str(kwargs)}"
            
            # Check cache
            if cache_key in _cache:
                cached_time, cached_value = _cache[cache_key]
                if time.time() - cached_time < ttl:
                    return cached_value
            
            # Call function and cache result
            result = func(*args, **kwargs)
            _cache[cache_key] = (time.time(), result)
            
            # Clean old entries (basic cleanup)
            if len(_cache) > 1000:
                current_time = time.time()
                expired_keys = [
                    k for k, (t, _) in _cache.items()
                    if current_time - t > ttl
                ]
                for k in expired_keys:
                    del _cache[k]
            
            return result
        
        return wrapper
    return decorator
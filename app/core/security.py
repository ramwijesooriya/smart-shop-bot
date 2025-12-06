import redis
from fastapi import Security, HTTPException, status
from fastapi.security import APIKeyHeader
from app.core.config import settings

# 1. Connect to Redis (Fail gracefully if not running)
try:
    r = redis.from_url(settings.REDIS_URL, decode_responses=True)
    r.ping()
except redis.ConnectionError:
    print("Warning: Redis not connected. Rate limiting disabled.")
    r = None

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

# 2. Database of your paying clients (SaaS Model)
CLIENTS = {
    "test-key": {"plan": "free", "limit": 10},
    "premium-key": {"plan": "pro", "limit": 1000}
}

async def verify_api_key(api_key: str = Security(api_key_header)):
    if not api_key or api_key not in CLIENTS:
        raise HTTPException(status_code=403, detail="Invalid API Key")
    
    # Rate Limiting Logic
    if r:
        key = f"limit:{api_key}"
        used = r.incr(key)
        if used == 1:
            r.expire(key, 60) # Reset every minute
        
        if used > CLIENTS[api_key]["limit"]:
            raise HTTPException(status_code=429, detail="Rate limit exceeded")
    
    return api_key
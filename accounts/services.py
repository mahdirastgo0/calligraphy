import random
import hashlib
import time
import redis
from django.conf import settings

r = redis.Redis.from_url(settings.REDIS_URL, decode_responses=True)

def _hash(code: str) -> str:
    return hashlib.sha256(code.encode("utf-8")).hexdigest()

def _otp_key(phone: str) -> str:
    return f"otp:{phone}"

def _cooldown_key(phone: str) -> str:
    return f"otp_cooldown:{phone}"

def request_otp(phone: str) -> None:
    # جلوگیری از درخواست پشت‌سرهم
    if r.exists(_cooldown_key(phone)):
        raise ValueError("COOLDOWN")

    code = f"{random.randint(0, 999999):06d}"
    payload = {
        "hash": _hash(code),
        "attempts": "0",
        "ts": str(int(time.time())),
    }
    r.hset(_otp_key(phone), mapping=payload)
    r.expire(_otp_key(phone), settings.OTP_TTL_SECONDS)

    r.set(_cooldown_key(phone), "1", ex=settings.OTP_RESEND_COOLDOWN_SECONDS)

    # TODO: اینجا پیامک واقعی بزن. فعلاً لاگ می‌کنیم:
    print(f"[OTP] phone={phone} code={code}")

def verify_otp(phone: str, code: str) -> bool:
    key = _otp_key(phone)
    data = r.hgetall(key)
    if not data:
        return False

    attempts = int(data.get("attempts", "0"))
    if attempts >= settings.OTP_MAX_ATTEMPTS:
        r.delete(key)
        return False

    ok = (_hash(code) == data.get("hash"))
    if ok:
        r.delete(key)
        return True

    r.hset(key, "attempts", str(attempts + 1))
    return False

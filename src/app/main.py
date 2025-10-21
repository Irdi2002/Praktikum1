"""Entry point for the development container.

This module performs lightweight health checks against MongoDB and Redis so
that developers get immediate feedback when the compose stack starts. It is not
intended to represent the final application logic.
"""

from __future__ import annotations

import logging
import os
import time

from pymongo import MongoClient
from pymongo.errors import PyMongoError
import redis
from redis.exceptions import RedisError

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("app.startup")

DEFAULT_MONGO_URI = "mongodb://devadmin:devpassword@mongodb:27017/ah03?authSource=admin"
DEFAULT_REDIS_URL = "redis://:devredis@redis:6379/0"


def get_env(name: str, fallback: str) -> str:
    """Return an environment variable with a fallback."""
    value = os.getenv(name)
    if not value:
        logger.warning("Environment variable %s is not set; using default.", name)
        return fallback
    return value


def wait_for_mongo(uri: str, retries: int = 5, delay: float = 2.0) -> bool:
    """Attempt to connect to MongoDB with simple retries."""
    for attempt in range(1, retries + 1):
        try:
            client = MongoClient(uri, serverSelectionTimeoutMS=2000)
            client.admin.command("ping")
        except PyMongoError as exc:
            logger.warning(
                "MongoDB connection attempt %s/%s failed: %s", attempt, retries, exc
            )
            time.sleep(delay)
        else:
            logger.info("MongoDB connection established.")
            return True
    return False


def wait_for_redis(url: str, retries: int = 5, delay: float = 2.0) -> bool:
    """Attempt to connect to Redis with simple retries."""
    for attempt in range(1, retries + 1):
        try:
            client = redis.Redis.from_url(url)
            client.ping()
        except RedisError as exc:
            logger.warning(
                "Redis connection attempt %s/%s failed: %s", attempt, retries, exc
            )
            time.sleep(delay)
        else:
            logger.info("Redis connection established.")
            return True
    return False


def main() -> None:
    mongo_uri = get_env("MONGO_URI", DEFAULT_MONGO_URI)
    redis_url = get_env("REDIS_URL", DEFAULT_REDIS_URL)

    mongo_ready = wait_for_mongo(mongo_uri)
    redis_ready = wait_for_redis(redis_url)

    if not mongo_ready or not redis_ready:
        logger.error("Unable to connect to required services; exiting.")
        raise SystemExit(1)

    logger.info("Development container is ready. Press Ctrl+C to exit.")
    try:
        while True:
            time.sleep(60)
    except KeyboardInterrupt:
        logger.info("Shutting down.")


if __name__ == "__main__":
    main()

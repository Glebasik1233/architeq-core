import os
from celery import Celery
from celery.utils.time import timezone

celery_app = Celery(
    'architeq_worker',
    broker=os.getenv('REDIS_URL', 'redis//localhost:6379/0'),
    backend=os.getenv('REDIS_URL', 'redis//localhost:6379/0')
)

celery_app.conf.update(
    task_seriializer='json',
    accept_content=['json'],
    result_serializer='json',

    timezone="UTC",
    enable_utc=True,
)
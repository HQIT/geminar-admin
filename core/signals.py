"""
信号处理 - 发送任务到 Worker
"""
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Avatar, GenerationOrder, Speaker
from .serializers import AvatarSerializer, GenerationOrderWorkerSerializer
from celery import current_app

import logging

_logger = logging.getLogger(__name__)


def send_task_to_worker(task_name, *args, **kwargs):
    """发送任务到远程 worker"""
    current_app.send_task(task_name, args=args, kwargs=kwargs)


@receiver(post_save, sender=Avatar)
def avatar_post_save_handler(sender, instance, created, **kwargs):
    if created:
        _logger.debug(f"new avatar created: {instance.name}")
        serializer = AvatarSerializer(instance)
        data = dict(serializer.data)
        data['id'] = str(data['id'])
        send_task_to_worker('worker.tasks.handle_avatar_created', data)


@receiver(post_save, sender=GenerationOrder)
def generation_order_created(sender, instance, created, **kwargs):
    if created:
        _logger.debug(f"GenerationOrder created with id: {instance.id}")
        serializer = GenerationOrderWorkerSerializer(instance)
        data = dict(serializer.data)
        data['id'] = str(data['id'])
        data['seminar_id'] = str(data['seminar_id'])
        send_task_to_worker('worker.tasks.handle_generation_order_created', data)
        _logger.info(f"handle_generation_order_created event commited")


@receiver(post_delete, sender=GenerationOrder)
def generation_order_deleted(sender, instance, **kwargs):
    _logger.debug(f"GenerationOrder deleted with id: {instance.id}")


@receiver(post_save, sender=Speaker)
def speaker_post_save_handler(sender, instance, created, **kwargs):
    if created:
        _logger.debug(f"speaker created: {instance.name}")
        data = {
            'id': str(instance.id),
            'avatar': {
                'portrait_path': instance.avatar.portrait.path if instance.avatar else None
            }
        }
        send_task_to_worker('worker.tasks.handle_speaker_created', data)


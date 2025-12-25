from __future__ import absolute_import, unicode_literals
import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'geminar_admin.settings')

app = Celery('geminar_admin')
app.config_from_object('django.conf:settings', namespace='CELERY')


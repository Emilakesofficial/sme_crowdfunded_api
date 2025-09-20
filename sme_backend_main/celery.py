import os
from celery import Celery

# set the default Django settings module for the 'celery' program.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sme_backend_main.settings')

app = Celery('sme_backend_main')

#load settings from django settings using CELERY prefix
app.config_from_object('django.conf:settings', namespace='CELERY')

# autodiscover tasks from all registered apps
app.autodiscover_tasks()
from django.contrib import admin
from .models import CronJobControl

@admin.register(CronJobControl)
class CronJobControlAdmin(admin.ModelAdmin):
    list_display = ('is_enabled', 'updated_at')

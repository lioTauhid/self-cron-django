from django.db import models

class CronJobControl(models.Model):
    """
    Admin-controlled switch for enabling/disabling the image cron job
    """
    is_enabled = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Image Cron Enabled: {self.is_enabled}"

    class Meta:
        verbose_name = "Image CRON Control"
        verbose_name_plural = "Image CRON Control"



class CronJobControl(models.Model):
    is_enabled = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Image Cron Job Enabled" if self.is_enabled else "Image Cron Job Disabled"

    class Meta:
        verbose_name = "CRON Job Control"
        verbose_name_plural = "CRON Job Control"

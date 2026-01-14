import uuid
import requests
from io import BytesIO
from pathlib import Path
from PIL import Image

from django.conf import settings
from django_cron import CronJobBase, Schedule

from .models import CronJobControl


class ImageDownloadCronJob(CronJobBase):
    """
    Downloads an image every 5 minutes (default)
    """

    RUN_EVERY_MINS = 5
    schedule = Schedule(run_every_mins=RUN_EVERY_MINS)
    code = 'image_cron.image_download'

    IMAGE_URL = 'https://picsum.photos/200/300'

    def do(self):
        # Check admin toggle
        control = CronJobControl.objects.first()
        if control and not control.is_enabled:
            return

        images_dir = Path(settings.MEDIA_ROOT) / 'images'
        images_dir.mkdir(parents=True, exist_ok=True)

        response = requests.get(self.IMAGE_URL, timeout=10)
        response.raise_for_status()

        image = Image.open(BytesIO(response.content)).convert('RGB')

        uid = uuid.uuid4().hex
        image_path = images_dir / f"{uid}.jpg"
        thumb_path = images_dir / f"{uid}_thumb.jpg"

        # Save original image
        image.save(image_path, 'JPEG')

        # Create thumbnail
        thumbnail = image.copy()
        thumbnail.thumbnail((100, 100))
        thumbnail.save(thumb_path, 'JPEG')

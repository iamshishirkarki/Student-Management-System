from django.db import models
from django.utils.text import slugify
import uuid

class Notice(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date_posted = models.DateField(auto_now_add=True)
    slug = models.SlugField(max_length=255, unique=True, blank=True)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            unique_slug = base_slug
            counter = 1
            while Notice.objects.filter(slug=unique_slug).exists():
                unique_slug = f"{base_slug}-{counter}"
                counter += 1
            if not unique_slug:
                unique_slug = str(uuid.uuid4())[:8]
            self.slug = unique_slug
        super().save(*args, **kwargs)

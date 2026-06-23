from django.db import models
from django.utils.text import slugify
from django.db import IntegrityError, transaction


class Subject(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)
    description = models.TextField(null=True, blank=True)
    slug = models.SlugField(max_length=255, unique=True, blank=True)

    def __str__(self):
        return f"{self.name} ({self.code})"

    def save(self, *args, **kwargs):
        if self.slug:
            return super().save(*args, **kwargs)

        base_slug = slugify(f"{self.name}-{self.code}")
        unique_slug = base_slug
        num = 1

        while True:
            try:
                self.slug = unique_slug
                with transaction.atomic():
                    return super().save(*args, **kwargs)
            except IntegrityError:
                unique_slug = f"{base_slug}-{num}"
                num += 1

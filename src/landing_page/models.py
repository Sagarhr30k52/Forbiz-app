from django.db import models

from base.models import CreateUpdateModel


class Slider(CreateUpdateModel):
    title = models.CharField(max_length=120)
    text = models.TextField(blank=True)
    image = models.ImageField(upload_to="landing_page/slider/")
    link = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.title

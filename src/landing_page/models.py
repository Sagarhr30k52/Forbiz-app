from django.db import models

from base.models import CreateUpdateModel


class Slider(CreateUpdateModel):
    title = models.CharField(max_length=120)
    text = models.TextField(blank=True)
    image = models.ImageField(upload_to="landing_page/slider/")
    link = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.title


class FeaturedApplication(CreateUpdateModel):
    order = models.PositiveIntegerField()
    is_active = models.BooleanField(default=True)
    data = models.JSONField()
    # data = {
    #     title: "",
    #     sub_title: "",
    #     footer: "",
    #     link: "",
    #     applications: [
    #         {
    #             id: 1,
    #             order: 1,
    #             is_active: true,
    #         }
    #     ]
    # }

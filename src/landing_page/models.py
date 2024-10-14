from django.conf import settings
from django.db import models

from application.models import Category, Type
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


class MainApplication(CreateUpdateModel):
    class ApplicationStatus(models.TextChoices):
        New = "new", "New"
        APPROVED = "approved", "APPROVED"
        REJECTED = "reject", "REJECTED"
        ARCHIVED = "archived", "ARCHIVED"

    link = models.URLField()
    channel = models.CharField(max_length=50, blank=True, null=True)
    distribution = models.CharField(max_length=50, blank=True, null=True)
    type = models.CharField(max_length=50, blank=True, null=True)
    title = models.CharField(max_length=50, blank=True, null=True)
    posting_time = models.DateTimeField(blank=True, null=True)
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, blank=True
    )
    owner = models.CharField(max_length=50, blank=True, null=True)
    description = models.TextField(null=True, blank=True)
    image = models.ImageField(
        upload_to="main-application/img/", blank=True, null=True
    )
    application_type = models.ForeignKey(
        Type, on_delete=models.SET_NULL, null=True, blank=True
    )
    status = models.CharField(
        max_length=12,
        choices=ApplicationStatus.choices,
        default=ApplicationStatus.New,
    )
    json_data = models.JSONField(default={}, blank=True, null=True)
    tags = models.JSONField(default={}, blank=True, null=True)

    def __str__(self) -> str:
        return self.link

from django.contrib.auth.models import User
from django.db import models

from base.models import CreateUpdateModel


class Category(CreateUpdateModel):
    """
    This model will be used for storing goals
    """

    logo = models.ImageField(upload_to="category/", blank=True, null=True)
    name = models.CharField(max_length=20, unique=True)
    description = models.CharField(max_length=500, blank=True, null=True)


class Type(CreateUpdateModel):
    logo = models.ImageField(upload_to="type/", blank=True, null=True)
    name = models.CharField(max_length=20, unique=True)
    description = models.CharField(max_length=500, blank=True, null=True)


class Application(CreateUpdateModel):
    uuid = models.UUIDField()
    name = models.CharField(max_length=50)
    logo = models.ImageField(
        upload_to="application/logo/", blank=True, null=True
    )
    sub_name = models.CharField(max_length=50, blank=True, null=True)
    affiliate_link = models.URLField()
    about = models.TextField(null=True, blank=True)
    application_type = models.ForeignKey(
        Type, on_delete=models.SET_NULL, null=True, blank=True
    )
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, blank=True
    )
    application_level = models.PositiveIntegerField()
    users_count = models.CharField(max_length=50, blank=True, null=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)


class ApplicationImages(CreateUpdateModel):
    feature_image = models.ImageField(
        upload_to="application/images/<application_name>"  # TODO: Update this
    )
    order = models.PositiveIntegerField()
    application = models.ForeignKey(Application, on_delete=models.CASCADE)


class Store(CreateUpdateModel):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    application = models.ForeignKey(Application, on_delete=models.CASCADE)


class SimilarApplication(CreateUpdateModel):
    main_app = models.ForeignKey(Application, on_delete=models.CASCADE)
    similar = models.ForeignKey(Application, on_delete=models.CASCADE)

    class Meta:
        unique_together = ("main_app", "similar")

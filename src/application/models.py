# from django.contrib.auth.models import User
from django.conf import settings
from django.db import models

from base.models import CreateUpdateModel


class Category(CreateUpdateModel):
    """
    This model will be used for storing category
    """

    logo = models.ImageField(upload_to="category/", blank=True, null=True)
    name = models.CharField(max_length=20, unique=True)
    description = models.CharField(max_length=500, blank=True, null=True)
    is_active = models.BooleanField(default=False)

    def __str__(self) -> str:
        return self.name


class Type(CreateUpdateModel):
    """
    This model will be used for goals
    """

    logo = models.ImageField(upload_to="type/", blank=True, null=True)
    name = models.CharField(max_length=20, unique=True)
    description = models.CharField(max_length=500, blank=True, null=True)
    is_active = models.BooleanField(default=False)

    def __str__(self) -> str:
        return self.name


class Application(CreateUpdateModel):
    class ApplicationStatus(models.TextChoices):
        DRAFT = "draft", "Draft"
        ACTIVE = "active", "ACTIVE"
        ARCHIVE = "archive", "ARCHIVE"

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
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE
    )
    status = models.CharField(
        max_length=12,
        choices=ApplicationStatus.choices,
        default=ApplicationStatus.DRAFT,
    )

    def __str__(self) -> str:
        return self.name


class ApplicationImages(CreateUpdateModel):
    feature_image = models.ImageField(
        upload_to="application/images/<application_name>"  # TODO: Update this
    )
    order = models.PositiveIntegerField()
    application = models.ForeignKey(Application, on_delete=models.CASCADE)

    def __str__(self) -> str:
        return self.application.name

    # def get_upload_path(self, filename):
    #     application_name = self.application.name.replace(" ", "_").lower()
    #     return f'application/images/{application_name}/{filename}'

    # feature_image = models.ImageField(upload_to=get_upload_path)


class Store(CreateUpdateModel):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE
    )
    application = models.ForeignKey(Application, on_delete=models.CASCADE)

    def __str__(self) -> str:
        return f"{self.owner} - {self.application.name}"


class SimilarApplication(CreateUpdateModel):
    main_app = models.ForeignKey(
        Application, related_name="similar_apps_for", on_delete=models.CASCADE
    )
    similar = models.ForeignKey(Application, on_delete=models.CASCADE)

    class Meta:
        unique_together = ("main_app", "similar")

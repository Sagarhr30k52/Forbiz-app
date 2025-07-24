# from django.contrib.auth.models import User
from django.conf import settings
from django.db import models
import re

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


class Post(CreateUpdateModel):
    class PostStatus(models.TextChoices):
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
    post_type = models.ForeignKey(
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
        choices=PostStatus.choices,
        default=PostStatus.DRAFT,
    )

    def __str__(self) -> str:
        return self.name

def post_image_upload_path(instance, filename):
    try:
        post_name = instance.post.name
        # Remove invalid characters for Windows filenames
        post_name = re.sub(r'[<>:"/\\|?*]', '', post_name)
        post_name = post_name.replace(" ", "_").lower()
    except Exception:
        post_name = "unknown"
    return f'application/images/{post_name}/{filename}'


class PostImages(CreateUpdateModel):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, null=True)
    feature_image = models.ImageField(upload_to=post_image_upload_path)
    order = models.PositiveIntegerField()

    def __str__(self) -> str:
        return self.post.name if self.post else "No Post"

    # feature_image = models.ImageField(upload_to=get_upload_path)


class Store(CreateUpdateModel):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE
    )
    post = models.ForeignKey(Post, on_delete=models.CASCADE, null=True)

    def __str__(self) -> str:
        return f"{self.owner} - {self.post.name}"


class SimilarPost(CreateUpdateModel):
    main_post = models.ForeignKey(
        Post, related_name="similar_posts_for", on_delete=models.CASCADE
    )
    similar = models.ForeignKey(Post, on_delete=models.CASCADE)

    class Meta:
        unique_together = ("main_post", "similar")

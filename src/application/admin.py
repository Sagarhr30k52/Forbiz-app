from django.contrib import admin

from .models import (
    Post,
    PostImages,
    Category,
    SimilarPost,
    Store,
    Type,
)

# Register your models here.
admin.site.register(Category)
admin.site.register(Type)
admin.site.register(Post)
admin.site.register(PostImages)
admin.site.register(Store)
admin.site.register(SimilarPost)

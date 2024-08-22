from django.contrib import admin

from .models import (
    Application,
    ApplicationImages,
    Category,
    SimilarApplication,
    Store,
    Type,
)

# Register your models here.
admin.site.register(Category)
admin.site.register(Type)
admin.site.register(Application)
admin.site.register(ApplicationImages)
admin.site.register(Store)
admin.site.register(SimilarApplication)

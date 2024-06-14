from django.contrib import admin

from .models import Application, ApplicationImages, Category, Type

# Register your models here.
admin.site.register(Category)
admin.site.register(Type)
admin.site.register(Application)
admin.site.register(ApplicationImages)

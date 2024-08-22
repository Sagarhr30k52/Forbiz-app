from django.contrib import admin

from .models import FeaturedApplication, Slider

# Register your models here.
admin.site.register(Slider)
admin.site.register(FeaturedApplication)

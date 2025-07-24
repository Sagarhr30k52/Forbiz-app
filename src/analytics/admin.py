from django.contrib import admin

from .models import (
    # AnalyticsModel,
    ApplicationAnalytics,
    ApplicationView,
    StoreAnalytics,
)

# Register your models here.
# admin.site.register(AnalyticsModel)
admin.site.register(ApplicationAnalytics)
admin.site.register(StoreAnalytics)
admin.site.register(ApplicationView)

# from django.contrib.auth.models import User
from django.conf import settings
from django.db import models

from application.models import Application, Store
from base.models import CreateUpdateModel


class AnalyticsModel(CreateUpdateModel):
    view_count = models.PositiveIntegerField(default=0)
    button_click_count = models.PositiveIntegerField(default=0)
    conversion_count = models.PositiveIntegerField(default=0)
    view_time_in_seconds = models.PositiveIntegerField(
        default=0, verbose_name="Time in seconds"
    )

    class Meta:
        abstract = True

    def increment_view_count(self):
        self.view_count += 1
        self.save()

    def increment_button_click_count(self):
        self.button_click_count += 1
        self.save()

    def increment_conversion_count(self):
        self.conversion_count += 1
        self.save()

    def update_view_time_in_seconds(self, seconds):
        self.view_time_in_seconds += seconds
        self.save()


class ApplicationAnalytics(AnalyticsModel):
    application = models.ForeignKey(
        Application, on_delete=models.SET_NULL, null=True, blank=True
    )


class StoreAnalytics(AnalyticsModel):
    store = models.ForeignKey(
        Store, on_delete=models.SET_NULL, null=True, blank=True
    )


class ApplicationView(CreateUpdateModel):
    view_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    ip = models.GenericIPAddressField(null=True, blank=True)

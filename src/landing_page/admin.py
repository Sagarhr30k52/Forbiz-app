from django.contrib import admin, messages
from django.utils.translation import ngettext

from .models import FeaturedApplication, MainApplication, Slider

# Register your models here.
admin.site.register(Slider)
admin.site.register(FeaturedApplication)


@admin.action(description="Mark selected Applications as Approved")
def mark_approved(self, request, queryset):
    updated = queryset.update(
        status=MainApplication.ApplicationStatus.APPROVED
    )
    self.message_user(
        request,
        ngettext(
            "%d apps was successfully approved.",
            "%d apps were successfully approved",
            updated,
        )
        % updated,
        messages.SUCCESS,
    )


@admin.action(description="Mark selected Applications as Rejected")
def mark_reject(self, request, queryset):
    updated = queryset.update(
        status=MainApplication.ApplicationStatus.REJECTED
    )
    self.message_user(
        request,
        ngettext(
            "%d apps was successfully rejected.",
            "%d apps were successfully rejected.",
            updated,
        )
        % updated,
        messages.SUCCESS,
    )


@admin.register(MainApplication)
class MainApplicationAdmin(admin.ModelAdmin):
    list_display = ("title", "type", "created_at", "status")
    list_filter = ("status", "type")
    actions = (mark_approved, mark_reject)

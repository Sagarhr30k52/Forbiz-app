from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("landing/", include("landing_page.urls")),
    path("accounts/", include("accounts.urls")),
    path("analytics/", include("analytics.urls")),
    path("application/", include("application.urls")),
]

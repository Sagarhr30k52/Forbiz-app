from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    ApplicationAnalyticsViewSet,
    ApplicationViewViewSet,
    StoreAnalyticsViewSet,
)

router = DefaultRouter()
router.register(r"application-analytics", ApplicationAnalyticsViewSet)
router.register(r"store-analytics", StoreAnalyticsViewSet)
router.register(r"application-view", ApplicationViewViewSet)

urlpatterns = [
    path("", include(router.urls)),
]

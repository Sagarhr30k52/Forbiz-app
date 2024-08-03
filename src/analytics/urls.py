from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    ApplicationAnalyticsViewSet,
    ApplicationViewViewSet,
    StoreAnalyticsViewSet,
)

router = DefaultRouter()
router.register("application-analytics", ApplicationAnalyticsViewSet)
router.register("store-analytics", StoreAnalyticsViewSet)
router.register("application-view", ApplicationViewViewSet)

urlpatterns = [
    path("", include(router.urls)),
]

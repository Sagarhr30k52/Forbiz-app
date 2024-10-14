from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    FeaturedApplicationViewSet,
    MainApplicationViewSet,
    SliderViewSet,
)

router = DefaultRouter()
router.register("slider", SliderViewSet)
router.register("featured-applications", FeaturedApplicationViewSet)
router.register("main-applications", MainApplicationViewSet)

urlpatterns = [
    path("", include(router.urls)),
]

# project/urls.py

from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import FeaturedApplicationViewSet, SliderViewSet

router = DefaultRouter()
router.register("slider", SliderViewSet)
router.register("featured-applications", FeaturedApplicationViewSet)

urlpatterns = [
    path("", include(router.urls)),
]

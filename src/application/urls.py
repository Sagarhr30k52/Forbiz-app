from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    ApplicationImagesViewSet,
    ApplicationViewSet,
    CategoryViewSet,
    SimilarApplicationViewSet,
    StoreViewSet,
    TypeViewSet,
)

router = DefaultRouter()
router.register(r"category", CategoryViewSet)
router.register(r"type", TypeViewSet)
router.register(r"application", ApplicationViewSet)
router.register(r"application-images", ApplicationImagesViewSet)
router.register(r"store", StoreViewSet)
router.register(r"similar-application", SimilarApplicationViewSet)

urlpatterns = [
    path("", include(router.urls)),
]

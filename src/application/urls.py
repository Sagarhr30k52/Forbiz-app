from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    ApplicationDetailViewSet,
    ApplicationImagesViewSet,
    ApplicationViewSet,
    CategoryViewSet,
    SimilarApplicationViewSet,
    StoreViewSet,
    TypeViewSet,
)

router = DefaultRouter()
router.register("category", CategoryViewSet)
router.register("type", TypeViewSet)
router.register("application", ApplicationViewSet)
router.register(
    "application-details",
    ApplicationDetailViewSet,
    basename="application-detail",
)
router.register("application-images", ApplicationImagesViewSet)
router.register("store", StoreViewSet)
router.register("similar-application", SimilarApplicationViewSet)

urlpatterns = [
    path("", include(router.urls)),
]

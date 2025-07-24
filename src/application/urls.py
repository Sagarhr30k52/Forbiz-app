from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    PostDetailViewSet,
    PostViewSet,
    PostImagesViewSet,
    CategoryViewSet,
    SimilarPostViewSet,
    StoreViewSet,
    TypeViewSet,
)

router = DefaultRouter()
router.register("Post-category", CategoryViewSet)
router.register("Post-type", TypeViewSet)
router.register("post", PostViewSet)
router.register(
    "post-details",
    PostDetailViewSet,
    basename="post-detail",
)
router.register("post-images", PostImagesViewSet)
router.register("store", StoreViewSet)
router.register("similar-post", SimilarPostViewSet)

urlpatterns = [
    path("", include(router.urls)),
]

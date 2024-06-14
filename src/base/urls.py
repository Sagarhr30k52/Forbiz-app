from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import CreateUpdateModelViewSet

router = DefaultRouter()
router.register(r"create-update", CreateUpdateModelViewSet)

urlpatterns = [
    path("", include(router.urls)),
]

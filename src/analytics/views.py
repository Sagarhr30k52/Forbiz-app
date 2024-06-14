from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets

from .filters import (
    ApplicationAnalyticsFilter,
    ApplicationViewFilter,
    StoreAnalyticsFilter,
)
from .models import ApplicationAnalytics, ApplicationView, StoreAnalytics
from .serializers import (
    ApplicationAnalyticsSerializer,
    ApplicationViewSerializer,
    StoreAnalyticsSerializer,
)


class ApplicationAnalyticsViewSet(viewsets.ModelViewSet):
    queryset = ApplicationAnalytics.objects.all()
    serializer_class = ApplicationAnalyticsSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = ApplicationAnalyticsFilter


class StoreAnalyticsViewSet(viewsets.ModelViewSet):
    queryset = StoreAnalytics.objects.all()
    serializer_class = StoreAnalyticsSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = StoreAnalyticsFilter


class ApplicationViewViewSet(viewsets.ModelViewSet):
    queryset = ApplicationView.objects.all()
    serializer_class = ApplicationViewSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = ApplicationViewFilter

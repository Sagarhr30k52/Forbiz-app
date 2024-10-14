from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .filters import (
    FeaturedApplicationFilter,
    MainApplicationFilter,
    SliderFilter,
)
from .models import FeaturedApplication, MainApplication, Slider
from .serializers import (
    DetailedFeaturedApplicationSerializer,
    FeaturedApplicationSerializer,
    MainApplicationSerializer,
    SliderSerializer,
)


class SliderViewSet(viewsets.ModelViewSet):
    queryset = Slider.objects.all()
    serializer_class = SliderSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = SliderFilter


class FeaturedApplicationViewSet(viewsets.ModelViewSet):
    queryset = FeaturedApplication.objects.all().order_by("order")
    serializer_class = FeaturedApplicationSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = FeaturedApplicationFilter

    @action(
        detail=False,
        methods=["GET"],
        serializer_class=DetailedFeaturedApplicationSerializer,
    )
    def get_detailed_view(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


class MainApplicationViewSet(viewsets.ModelViewSet):
    queryset = MainApplication.objects.all()
    serializer_class = MainApplicationSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = MainApplicationFilter

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets

from .filters import FeaturedApplicationFilter, SliderFilter
from .models import FeaturedApplication, Slider
from .serializers import FeaturedApplicationSerializer, SliderSerializer


class SliderViewSet(viewsets.ModelViewSet):
    queryset = Slider.objects.all()
    serializer_class = SliderSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = SliderFilter


class FeaturedApplicationViewSet(viewsets.ModelViewSet):
    queryset = FeaturedApplication.objects.all()
    serializer_class = FeaturedApplicationSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = FeaturedApplicationFilter

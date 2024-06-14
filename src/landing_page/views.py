from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets

from .filters import SliderFilter
from .models import Slider
from .serializers import SliderSerializer


class SliderViewSet(viewsets.ModelViewSet):
    queryset = Slider.objects.all()
    serializer_class = SliderSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = SliderFilter

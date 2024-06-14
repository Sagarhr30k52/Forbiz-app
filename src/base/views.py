from rest_framework import viewsets

from .models import CreateUpdateModel
from .serializers import CreateUpdateModelSerializer


class CreateUpdateModelViewSet(viewsets.ModelViewSet):
    queryset = CreateUpdateModel.objects.all()
    serializer_class = CreateUpdateModelSerializer

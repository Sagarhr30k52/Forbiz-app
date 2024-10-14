from django.conf import settings
from rest_framework import serializers

from .models import CreateUpdateModel


class CreateUpdateModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = CreateUpdateModel
        fields = "__all__"


class FullImageUrlField(serializers.ImageField):
    def to_representation(self, value):
        if value:
            return f"{settings.SITE_URL}{value.url}"
        return None

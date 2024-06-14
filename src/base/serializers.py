from rest_framework import serializers

from .models import CreateUpdateModel


class CreateUpdateModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = CreateUpdateModel
        fields = "__all__"

from rest_framework import serializers

from .models import FeaturedApplication, Slider


class SliderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Slider
        fields = "__all__"


class FeaturedApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeaturedApplication
        fields = "__all__"

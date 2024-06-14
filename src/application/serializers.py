from rest_framework import serializers

from .models import (
    Application,
    ApplicationImages,
    Category,
    SimilarApplication,
    Store,
    Type,
)


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"


class TypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Type
        fields = "__all__"


class ApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = "__all__"


class ApplicationImagesSerializer(serializers.ModelSerializer):
    class Meta:
        model = ApplicationImages
        fields = "__all__"


class StoreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = "__all__"


class SimilarApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = SimilarApplication
        fields = "__all__"

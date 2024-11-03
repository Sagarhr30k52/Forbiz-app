from rest_framework import serializers

from base.serializers import FullImageUrlField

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


class CategoryMainApplicationSerializer(serializers.ModelSerializer):
    from landing_page.serializers import MainApplicationSerializer

    mainapplication_set = MainApplicationSerializer(many=True, read_only=True)

    class Meta:
        model = Category
        fields = ("id", "name", "logo", "mainapplication_set")


class TypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Type
        fields = "__all__"


class ApplicationSerializer(serializers.ModelSerializer):

    logo = FullImageUrlField()

    class Meta:
        model = Application
        fields = "__all__"


class ApplicationImagesSerializer(serializers.ModelSerializer):
    feature_image = FullImageUrlField()

    class Meta:
        model = ApplicationImages
        fields = "__all__"


class ApplicationDetailSerializer(ApplicationSerializer):

    images = ApplicationImagesSerializer(many=True, read_only=True)
    category = CategorySerializer(read_only=True)
    application_type = TypeSerializer(read_only=True)
    # owner = (read_only=True)

    class Meta:
        model = Application
        fields = "__all__"

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        images = ApplicationImages.objects.filter(application=instance)
        representation["images"] = ApplicationImagesSerializer(
            images, many=True
        ).data
        return representation


class StoreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = "__all__"


class SimilarApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = SimilarApplication
        fields = "__all__"

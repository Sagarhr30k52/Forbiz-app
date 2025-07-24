from rest_framework import serializers

from base.serializers import FullImageUrlField

from .models import (
    Post,
    PostImages,
    Category,
    SimilarPost,
    Store,
    Type,
)


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"


class CategoryMainApplicationSerializer(serializers.ModelSerializer):
    from landing_page.serializers import MainApplicationSerializer

    mainapplications = MainApplicationSerializer(many=True, read_only=True)

    class Meta:
        model = Category
        fields = ("id", "name", "logo", "mainapplications")


class TypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Type
        fields = "__all__"


class PostSerializer(serializers.ModelSerializer):

    logo = FullImageUrlField()

    class Meta:
        model = Post
        fields = "__all__"


class PostImagesSerializer(serializers.ModelSerializer):
    feature_image = FullImageUrlField()

    class Meta:
        model = PostImages
        fields = "__all__"


class PostDetailSerializer(PostSerializer):

    images = PostImagesSerializer(many=True, read_only=True)
    category = CategorySerializer(read_only=True)
    post_type = TypeSerializer(read_only=True)
    # owner = (read_only=True)

    class Meta:
        model = Post
        fields = "__all__"

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        images = PostImages.objects.filter(post=instance)
        representation["images"] = PostImagesSerializer(
            images, many=True
        ).data
        return representation


class StoreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = "__all__"


class SimilarPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = SimilarPost
        fields = "__all__"

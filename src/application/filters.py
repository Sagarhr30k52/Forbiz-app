import django_filters

from .models import (
    Post,
    PostImages,
    Category,
    SimilarPost,
    Store,
    Type,
)


class CategoryFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr="icontains")
    is_active = django_filters.BooleanFilter()

    class Meta:
        model = Category
        fields = ["name", "is_active"]


class TypeFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr="icontains")
    is_active = django_filters.BooleanFilter()

    class Meta:
        model = Type
        fields = ["name", "is_active"]


class PostFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr="icontains")
    status = django_filters.ChoiceFilter(
        choices=Post.PostStatus.choices
    )
    post_level = django_filters.NumberFilter()
    min_post_level = django_filters.NumberFilter(
        field_name="post_level", lookup_expr="gte"
    )
    max_post_level = django_filters.NumberFilter(
        field_name="post_level", lookup_expr="lte"
    )
    owner = django_filters.CharFilter(
        field_name="owner__username", lookup_expr="icontains"
    )

    class Meta:
        model = Post
        fields = ["name", "status", "post_level", "owner"]


class PostImagesFilter(django_filters.FilterSet):
    post = django_filters.CharFilter(
        field_name="post__name", lookup_expr="icontains"
    )
    order = django_filters.NumberFilter()
    min_order = django_filters.NumberFilter(
        field_name="order", lookup_expr="gte"
    )
    max_order = django_filters.NumberFilter(
        field_name="order", lookup_expr="lte"
    )

    class Meta:
        model = PostImages
        fields = ["post", "order"]


class StoreFilter(django_filters.FilterSet):
    owner = django_filters.CharFilter(
        field_name="owner__username", lookup_expr="icontains"
    )
    Post = django_filters.CharFilter(
        field_name="post__name", lookup_expr="icontains"
    )

    class Meta:
        model = Store
        fields = ["owner", "Post"]


class SimilarApplicationFilter(django_filters.FilterSet):
    main_app = django_filters.CharFilter(
        field_name="main_app__name", lookup_expr="icontains"
    )
    similar = django_filters.CharFilter(
        field_name="similar__name", lookup_expr="icontains"
    )

    class Meta:
        model = SimilarPost
        fields = ["main_post", "similar"]

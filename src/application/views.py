from django.db.models import Prefetch
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from landing_page.models import MainApplication

from .filters import (
    PostFilter,
    PostImagesFilter,
    CategoryFilter,
    SimilarApplicationFilter,
    StoreFilter,
    TypeFilter,
)
from .models import (
    Post,
    PostImages,
    Category,
    SimilarPost,
    Store,
    Type,
)
from .serializers import (
    PostDetailSerializer,
    PostImagesSerializer,
    PostSerializer,
    CategoryMainApplicationSerializer,
    CategorySerializer,
    SimilarPostSerializer,
    StoreSerializer,
    TypeSerializer,
)


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = CategoryFilter

    @action(
        detail=False,
        methods=["GET"],
        serializer_class=CategoryMainApplicationSerializer,
    )
    def main_application_details(self, request, *args, **kwargs):
        from django.db.models import Prefetch

        queryset = self.filter_queryset(
            self.get_queryset()
            .prefetch_related(
                Prefetch(
                    "mainapplication_set",
                    queryset=MainApplication.objects.filter(
                        status=MainApplication.ApplicationStatus.APPROVED
                    ),
                    to_attr="mainapplications",
                )
            )
            .filter(
                mainapplication__status=MainApplication.ApplicationStatus.APPROVED
            )
        ).distinct()

        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


class TypeViewSet(viewsets.ModelViewSet):
    queryset = Type.objects.all()
    serializer_class = TypeSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = TypeFilter


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = PostFilter


class PostDetailViewSet(viewsets.ModelViewSet):
    queryset = (
        Post.objects.all()
        .select_related("post_type", "category", "owner")
        .prefetch_related(
            Prefetch(
                "postimages_set",
                queryset=PostImages.objects.order_by("order"),
            )
        )
    )
    serializer_class = PostDetailSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = PostFilter


class PostImagesViewSet(viewsets.ModelViewSet):
    queryset = PostImages.objects.all()
    serializer_class = PostImagesSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = PostImagesFilter


class StoreViewSet(viewsets.ModelViewSet):
    queryset = Store.objects.all()
    serializer_class = StoreSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = StoreFilter


class SimilarPostViewSet(viewsets.ModelViewSet):
    queryset = SimilarPost.objects.all()
    serializer_class = SimilarPostSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = SimilarApplicationFilter

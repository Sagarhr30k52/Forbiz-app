from django.db.models import Prefetch
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from landing_page.models import MainApplication

from .filters import (
    ApplicationFilter,
    ApplicationImagesFilter,
    CategoryFilter,
    SimilarApplicationFilter,
    StoreFilter,
    TypeFilter,
)
from .models import (
    Application,
    ApplicationImages,
    Category,
    SimilarApplication,
    Store,
    Type,
)
from .serializers import (
    ApplicationDetailSerializer,
    ApplicationImagesSerializer,
    ApplicationSerializer,
    CategoryMainApplicationSerializer,
    CategorySerializer,
    SimilarApplicationSerializer,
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


class ApplicationViewSet(viewsets.ModelViewSet):
    queryset = Application.objects.all()
    serializer_class = ApplicationSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = ApplicationFilter


class ApplicationDetailViewSet(viewsets.ModelViewSet):
    queryset = (
        Application.objects.all()
        .select_related("application_type", "category", "owner")
        .prefetch_related(
            Prefetch(
                "applicationimages_set",
                queryset=ApplicationImages.objects.order_by("order"),
            )
        )
    )
    serializer_class = ApplicationDetailSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = ApplicationFilter


class ApplicationImagesViewSet(viewsets.ModelViewSet):
    queryset = ApplicationImages.objects.all()
    serializer_class = ApplicationImagesSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = ApplicationImagesFilter


class StoreViewSet(viewsets.ModelViewSet):
    queryset = Store.objects.all()
    serializer_class = StoreSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = StoreFilter


class SimilarApplicationViewSet(viewsets.ModelViewSet):
    queryset = SimilarApplication.objects.all()
    serializer_class = SimilarApplicationSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = SimilarApplicationFilter

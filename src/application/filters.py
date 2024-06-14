import django_filters

from .models import (
    Application,
    ApplicationImages,
    Category,
    SimilarApplication,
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


class ApplicationFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr="icontains")
    status = django_filters.ChoiceFilter(
        choices=Application.ApplicationStatus.choices
    )
    application_level = django_filters.NumberFilter()
    min_application_level = django_filters.NumberFilter(
        field_name="application_level", lookup_expr="gte"
    )
    max_application_level = django_filters.NumberFilter(
        field_name="application_level", lookup_expr="lte"
    )
    owner = django_filters.CharFilter(
        field_name="owner__username", lookup_expr="icontains"
    )

    class Meta:
        model = Application
        fields = ["name", "status", "application_level", "owner"]


class ApplicationImagesFilter(django_filters.FilterSet):
    application = django_filters.CharFilter(
        field_name="application__name", lookup_expr="icontains"
    )
    order = django_filters.NumberFilter()
    min_order = django_filters.NumberFilter(
        field_name="order", lookup_expr="gte"
    )
    max_order = django_filters.NumberFilter(
        field_name="order", lookup_expr="lte"
    )

    class Meta:
        model = ApplicationImages
        fields = ["application", "order"]


class StoreFilter(django_filters.FilterSet):
    owner = django_filters.CharFilter(
        field_name="owner__username", lookup_expr="icontains"
    )
    application = django_filters.CharFilter(
        field_name="application__name", lookup_expr="icontains"
    )

    class Meta:
        model = Store
        fields = ["owner", "application"]


class SimilarApplicationFilter(django_filters.FilterSet):
    main_app = django_filters.CharFilter(
        field_name="main_app__name", lookup_expr="icontains"
    )
    similar = django_filters.CharFilter(
        field_name="similar__name", lookup_expr="icontains"
    )

    class Meta:
        model = SimilarApplication
        fields = ["main_app", "similar"]

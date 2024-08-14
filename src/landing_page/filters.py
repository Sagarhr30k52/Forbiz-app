import django_filters

from .models import FeaturedApplication, Slider


class SliderFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(lookup_expr="icontains")
    text = django_filters.CharFilter(lookup_expr="icontains")
    created_at = django_filters.DateTimeFilter()
    min_created_at = django_filters.DateTimeFilter(
        field_name="created_at", lookup_expr="gte"
    )
    max_created_at = django_filters.DateTimeFilter(
        field_name="created_at", lookup_expr="lte"
    )

    class Meta:
        model = Slider
        fields = ["title", "text", "created_at"]


class FeaturedApplicationFilter(django_filters.FilterSet):
    class Meta:
        model = FeaturedApplication
        exclude = "data"

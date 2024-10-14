import django_filters
from django.db.models import JSONField
from django_filters import CharFilter

from .models import FeaturedApplication, MainApplication, Slider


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


class MainApplicationFilter(django_filters.FilterSet):
    class Meta:
        model = MainApplication
        exclude = ["image", "json_data"]
        filter_overrides = {
            JSONField: {
                "filter_class": CharFilter,  # Use CharFilter for JSONField
                "extra": lambda f: {
                    "lookup_expr": "icontains",  # Custom filter logic for JSON
                },
            },
        }

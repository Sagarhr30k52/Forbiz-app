import django_filters

from .models import ApplicationAnalytics, ApplicationView, StoreAnalytics


class ApplicationAnalyticsFilter(django_filters.FilterSet):
    view_count = django_filters.NumberFilter()
    min_view_count = django_filters.NumberFilter(
        field_name="view_count", lookup_expr="gte"
    )
    max_view_count = django_filters.NumberFilter(
        field_name="view_count", lookup_expr="lte"
    )
    button_click_count = django_filters.NumberFilter()
    conversion_count = django_filters.NumberFilter()
    view_time_in_seconds = django_filters.NumberFilter()

    class Meta:
        model = ApplicationAnalytics
        fields = [
            "application",
            "view_count",
            "button_click_count",
            "conversion_count",
            "view_time_in_seconds",
        ]


class StoreAnalyticsFilter(django_filters.FilterSet):
    view_count = django_filters.NumberFilter()
    min_view_count = django_filters.NumberFilter(
        field_name="view_count", lookup_expr="gte"
    )
    max_view_count = django_filters.NumberFilter(
        field_name="view_count", lookup_expr="lte"
    )
    button_click_count = django_filters.NumberFilter()
    conversion_count = django_filters.NumberFilter()
    view_time_in_seconds = django_filters.NumberFilter()

    class Meta:
        model = StoreAnalytics
        fields = [
            "store",
            "view_count",
            "button_click_count",
            "conversion_count",
            "view_time_in_seconds",
        ]


class ApplicationViewFilter(django_filters.FilterSet):
    view_by = django_filters.CharFilter(
        field_name="view_by__username", lookup_expr="icontains"
    )
    ip = django_filters.CharFilter(lookup_expr="icontains")

    class Meta:
        model = ApplicationView
        fields = ["view_by", "ip"]

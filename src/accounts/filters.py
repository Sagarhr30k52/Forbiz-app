import django_filters

from .models import CustomUser


class CustomUserFilter(django_filters.FilterSet):
    email = django_filters.CharFilter(field_name="email", lookup_expr="iexact")
    first_name = django_filters.CharFilter(
        field_name="first_name", lookup_expr="icontains"
    )
    last_name = django_filters.CharFilter(
        field_name="last_name", lookup_expr="icontains"
    )
    mobile_number = django_filters.CharFilter(
        field_name="mobile_number", lookup_expr="iexact"
    )
    is_staff = django_filters.BooleanFilter(field_name="is_staff")
    is_active = django_filters.BooleanFilter(field_name="is_active")

    class Meta:
        model = CustomUser
        fields = [
            "email",
            "first_name",
            "last_name",
            "mobile_number",
            "is_staff",
            "is_active",
        ]


# class ClassificationFilterSet(filters.FilterSet):
#     class Meta:
#         model = Classification
#         fields = {
#             "id": ["exact", "in"],
#             "name": ["exact", "icontains"],
#             "description": ["exact", "icontains"],
#         }

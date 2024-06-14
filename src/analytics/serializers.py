from rest_framework import serializers

from .models import ApplicationAnalytics, ApplicationView, StoreAnalytics


class ApplicationAnalyticsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ApplicationAnalytics
        fields = "__all__"


class StoreAnalyticsSerializer(serializers.ModelSerializer):
    class Meta:
        model = StoreAnalytics
        fields = "__all__"


class ApplicationViewSerializer(serializers.ModelSerializer):
    class Meta:
        model = ApplicationView
        fields = "__all__"

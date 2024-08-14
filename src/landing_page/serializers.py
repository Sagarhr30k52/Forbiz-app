from rest_framework import serializers

from application.models import Application
from application.serializers import ApplicationSerializer

from .models import FeaturedApplication, Slider


class SliderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Slider
        fields = "__all__"


class FeaturedApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeaturedApplication
        fields = "__all__"


class DetailedFeaturedApplicationSerializer(FeaturedApplicationSerializer):
    application_details = serializers.SerializerMethodField()

    class Meta(FeaturedApplicationSerializer.Meta):
        fields = FeaturedApplicationSerializer.Meta.fields

    def get_application_details(self, obj):
        # {
        #     title: "",
        #     sub_title: "",
        #     footer: "",
        #     link: "",
        #     applications: [
        #         {
        #             id: 1,
        #             order: 1,
        #             is_active: true,
        #         }
        #     ]
        # }
        data = obj.data
        applications = data.get("applications", [])

        applications.sort(key=lambda x: x["order"])

        application_ids = [app["id"] for app in applications]

        fetched_applications = Application.objects.filter(
            id__in=application_ids
        )

        applications_lookup = {app.id: app for app in fetched_applications}

        for app in applications:
            app_id = app["id"]
            if app_id in applications_lookup:
                app["details"] = ApplicationSerializer(
                    applications_lookup[app_id]
                ).data

        return data

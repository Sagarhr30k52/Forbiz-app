import uuid

import requests
from django.core.files.base import ContentFile
from django.db import migrations


def download_images(urls, timeout=10):
    images = {}
    for url in urls:
        try:
            response = requests.get(url, timeout=timeout)
            if response.status_code == 200:
                images[url] = ContentFile(response.content)
            else:
                print(f"Failed to download image from {url}")
        except requests.RequestException as e:
            print(f"Error downloading image: {e}")
            images[url] = None
    return images


# def create_applications(apps, schema_editor):
    Application = apps.get_model("application", "Application")
    ApplicationImages = apps.get_model("application", "ApplicationImages")
    Store = apps.get_model("application", "Store")

    application_data = [
        {"start_id": 1, "end_id": 6, "type_id": 1, "category_id": 1},
        {"start_id": 6, "end_id": 11, "type_id": 2, "category_id": 2},
        {"start_id": 12, "end_id": 16, "type_id": 3, "category_id": 3},
        {"start_id": 17, "end_id": 21, "type_id": 3, "category_id": 3},
        {"start_id": 21, "end_id": 26, "type_id": 4, "category_id": 4},
        {"start_id": 27, "end_id": 31, "type_id": 5, "category_id": 5},
    ]

    feature_images = [
        "https://advertisingweek.com/wp-content/uploads/2022/03/169duolingo_hero.jpg",
        "https://cdn-images-1.medium.com/v2/resize:fit:800/0*Sv34Fa2E0360PEhZ.jpg",
        "https://thebrandhopper.com/wp-content/uploads/2024/08/duolingo-story.webp",
    ]

    # Logo URL for all applications
    logo_url = "https://design.duolingo.com/86230c9ad10d9f08b785.svg"

    # Download all images before the loop
    downloaded_images = download_images(feature_images + [logo_url])

    for data in application_data:
        for i in range(data["start_id"], data["end_id"]):
            app_logo = downloaded_images.get(logo_url)
            if app_logo:
                app = Application.objects.create(
                    uuid=uuid.uuid4(),
                    name=f"Duolingo {i}",
                    sub_name="Learn a new language",
                    affiliate_link="https://amzn.to/3SZW3wG",
                    about="The fun, effective and proven way to learn a language! With our free mobile app or web and a few minutes a day, everyone can Duolingo. Learn 30+ languages online with bite-size lessons based on science.",
                    application_type_id=data["type_id"],
                    category_id=data["category_id"],
                    application_level="3",
                    users_count="59M+",
                    owner_id=1,
                    status="active",
                )
                app.logo.save(f"duolingo_logo_{i}.svg", app_logo, save=True)

            for order, img_url in enumerate(feature_images, 1):
                img_content = downloaded_images.get(img_url)
                if img_content:
                    ApplicationImages.objects.create(
                        feature_image=ContentFile(
                            img_content.read(), f"app_{i}_image_{order}.jpg"
                        ),
                        order=order,
                        application=app,
                    )
            Store.objects.create(owner_id=1, application=app)


class Migration(migrations.Migration):

    dependencies = [
        ("application", "0002_auto_20240523_0657"),
    ]

    operations = [
        # migrations.RunPython(create_applications),
    ]

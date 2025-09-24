from django.urls import path, include

urlpatterns = [
    path("licenses/", include("licenses.urls.license_urls")),
    path("local/", include("licenses.urls.local_urls"))
]

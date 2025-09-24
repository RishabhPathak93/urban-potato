from django.urls import path, include
from ..views.local_views import LocalProvisionView, ChallengeRequestView, ChallengeAssertionView

urlpatterns = [
    path("provision/", LocalProvisionView.as_view(), name="local_provision"),
    path("challenge/", ChallengeRequestView.as_view(), name="request_challenge"),
    path("assertion/", ChallengeAssertionView.as_view(), name="assertion_request")
]

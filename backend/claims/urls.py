from django.urls import path
from .views import ProcessClaimView


urlpatterns = [
path('process-claim/', ProcessClaimView.as_view()),
]
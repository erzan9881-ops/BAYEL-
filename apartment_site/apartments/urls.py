from django.urls import path
from .views import ApartmentListAPIView

urlpatterns = [
    path('', ApartmentListAPIView.as_view(), name='apartment-api-list'),
]
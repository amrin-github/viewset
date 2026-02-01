from django.urls import path, include
from rest_framework.routers import DefaultRouter

from new_app import views

router = DefaultRouter()
router.register("snippets", views.UserViewSet, basename="snippet")

urlpatterns = [
    path("", views.home, name="home"),
    path("", include(router.urls)),
]
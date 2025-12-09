from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PostViewSet, import_from_api,dashboard

router = DefaultRouter()
router.register("posts", PostViewSet)

urlpatterns = [
    path("api/", include(router.urls)),
    path("api/import/", import_from_api),
    path("dashboard/", dashboard),

]

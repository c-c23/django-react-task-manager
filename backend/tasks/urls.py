from django.urls import path, include 
from rest_framework import routers
from tasks import views
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)


router= routers.DefaultRouter()
router.register(r'tasks', views.TaskView, 'tasks' )
#versionado de api
urlpatterns = [
    # Endpoints de la API (NO CAMBIA)
    path("api/v1/", include(router.urls)),

    # Esquema OpenAPI (JSON)
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),

    # Documentación Swagger UI
    path("docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),

    # Documentación alternativa ReDoc 
    path("redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
]


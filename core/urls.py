from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    NoteModelViewSet,
    SignupApiViewWithSchema,
    TokenObtainPairViewWithSchema,
    TokenRefreshViewWithSchema,
)

router = DefaultRouter()
router.register("notes", NoteModelViewSet, basename="notes")

urlpatterns = [
    path("auth/signup/", SignupApiViewWithSchema.as_view()),
    path("auth/login/", TokenObtainPairViewWithSchema.as_view()),
    path("auth/refresh/", TokenRefreshViewWithSchema.as_view()),

    path("", include(router.urls)),
]
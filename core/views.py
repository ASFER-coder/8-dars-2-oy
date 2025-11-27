from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from drf_spectacular.utils import extend_schema, OpenApiExample
from django.contrib.auth.models import User

from .serializers import SignupSerializer, NoteSerializer, LoginSerializer
from .models import Note


class SignupApiView(APIView):
    serializer_class = SignupSerializer

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {"success": "User successfully registered"},
            status=status.HTTP_201_CREATED,
        )


@extend_schema(tags=["Notes"])
class NoteModelViewSet(ModelViewSet):
    serializer_class = NoteSerializer
    queryset = Note.objects.all()
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def get_queryset(self):
        return Note.objects.filter(owner=self.request.user)

    @extend_schema(
        summary="Foydalanuvchining notelarini olish",
        description="Login qilgan foydalanuvchi notelari qaytariladi",
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @extend_schema(
        summary="Note yaratish",
        description="Foydalanuvchi faqat oz notelarini yaratadi",
        request=NoteSerializer,
        examples=[
            OpenApiExample(
                "Note Request",
                value={
                    "text": "hello",
                    "content": "nimadur"
                },
                request_only=True,
            ),
            OpenApiExample(
                "Note Response",
                value={
                    "id": 1,
                    "text": "hellooo",
                    "content": "Nimadur1",
                    "created_at": "2025-11-23",
                    "owner": 4,
                },
                response_only=True,
            ),
        ],
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

    @extend_schema(
        summary="ID boyicha note olish",
        description="Foydalanuvchi faqat ozi yaratgan noteni olish"
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    @extend_schema(
        summary="Note yangilash",
        description="Foydalanuvchi faqat oz noteni toliq yangilay oladi"
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)

    @extend_schema(
        summary="Note PATCH yangilash",
        description="Foydalanuvchi faqat oz noteni qisman yangilay oladi"
    )
    def partial_update(self, request, *args, **kwargs):
        return super().partial_update(request, *args, **kwargs)

    @extend_schema(
        summary="Note ochirish",
        description="Foydalanuvchi faqat oz noteni ochiradi"
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)


@extend_schema(
    tags=["Auth"],
    summary="Royxatdan otish",
    description="Yangi foydalanuvchini royxatdan otkazish",
)
class SignupApiViewWithSchema(SignupApiView):
    pass


@extend_schema(
    tags=["Auth"],
    summary="Login qilish",
    description="JWT token olish uchun login qilasiz",
    request=LoginSerializer,
    examples=[
        OpenApiExample(
            "Login Request",
            value={"username": "Anvarjon", "password": "Anvarjon"},
            request_only=True,
        ),
        OpenApiExample(
            "Login Response",
            value={
                "refresh": "",
                "access": ""
            },
            response_only=True,
        ),
    ],
)
class TokenObtainPairViewWithSchema(TokenObtainPairView):
    pass


@extend_schema(
    tags=["Auth"],
    summary="Refresh token",
    description="Access token muddati tugasa refresh token bilan yangilanadi",
)
class TokenRefreshViewWithSchema(TokenRefreshView):
    pass
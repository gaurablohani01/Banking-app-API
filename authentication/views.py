from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import UserLoginSerializer,UserRegisterSerializer,UserSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import permissions
from rest_framework.generics import RetrieveAPIView



class RegisterClass(APIView):

    def post(self, request):
        serializers = UserRegisterSerializer(data = request.data)
        serializers.is_valid(raise_exception=True)
        serializers.save()
        return Response({
                "messages":"User has been successfully created"
            }, status=status.HTTP_201_CREATED)

class LoginClass(APIView):
    def post(self,request):
        serializers = UserLoginSerializer(data = request.data)
        serializers.is_valid(raise_exception=True)
        user = serializers._validated_data.get("user")
        refresh = RefreshToken.for_user(user)

        return Response({
            "message":"You have been successfully logged in",
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "username": user.username
        }, status=status.HTTP_200_OK)
    


class UserView(RetrieveAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = UserSerializer

    def get_object(self):
        return self.request.user
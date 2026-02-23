from rest_framework.response import Response
from .serializers import UserSerializer, UserDetailSerializer, UserLoginSerializer
from rest_framework.views import APIView
from .models import User
from rest_framework import status
from django.contrib.auth import authenticate


class UserAPIView(APIView):
    def get(self, request):

        users = User.objects.filter(trash=False)
        data = UserDetailSerializer(users, many=True).data

        return Response(data={"data": data, "message": "All user details fetched"})

    def post(self, request):

        ser = UserSerializer(data=request.data)
        if ser.is_valid():
            user = User.objects.create_user(
                email=ser.validated_data["email"],
                password=ser.validated_data["password"],
            )
            user = UserDetailSerializer(user).data
            return Response(
                data={"message": "User added successfully", "data": user},
                status=status.HTTP_201_CREATED,
            )

        return Response(
            data={"message": "Could not add user details !!", "data": ser.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )


class UserLoginAPIView(APIView):
    def post(self, request):

        ser = UserLoginSerializer(data=request.data)
        if ser.is_valid():
            email = ser.validated_data.get("email")
            password = ser.validated_data.get("password")

            user = authenticate(request, email=email, password=password)
            print(user)
            if user is not None:
                return Response(
                    data={"message": "User logged in successfully !!", "data": []}
                )
            return Response(
                data={"message": "Email or password does not match !!", "data": []}
            )
        return Response(data={"message": "Could not looged in", "error": ser.errors})

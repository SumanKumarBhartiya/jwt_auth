from rest_framework.response import Response
from .serializers import UserSerializer
from rest_framework.decorators import api_view
from rest_framework.views import APIView


@api_view(["POST", "GET", "PUT"])
def function_api(request):
    if request.method == "POST":
        serializer = UserSerializer(data = request.data)
        if serializer.is_valid():
            return Response(
                data={
                    "message" : "This is valid data",
                    "data" : serializer.data
                }
            )
        return Response(
            data={
                "message" : "This is invalid data",
                "data": [],
                "error" : serializer.errors
            }
        )
    if request.method == "PUT":
        serializer = UserSerializer(data = request.data)
        if serializer.is_valid():
            return Response(
                data={
                    "message" : "This is PUT data",
                    "data" : serializer.data
                }
            )
        return Response(
            data={
                "message" : "This is invalid PUT data",
                "data": [],
                "error" : serializer.errors
            }
        )
    return Response(
        data={
            "message" : "This is get method"
        }
    )

class StudentAPIView(APIView):

    def get(self, request):

        return Response(data={"message": "THIS IS GET METHOD"})
    def post(self, request):

        ser = UserSerializer(data=request.data)
        if ser.is_valid():
            return Response(data={"message": "THIS IS POST METHOD", "data" : ser.data})

        return Response(data={"message": "THIS IS POST METHOD Error", "data" : ser.errors})
    def put(self, request):

        return Response(data={"message": "THIS IS PUT METHOD"})
    def patch(self, request):

        return Response(data={"message": "THIS IS PATCH METHOD"})
    
    def delete(self, request):

        return Response(data={"message": "THIS IS DELETE METHOD"})

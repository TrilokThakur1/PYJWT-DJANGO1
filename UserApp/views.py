import jwt
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import UserModel
from .serializer import UserSerializer

secret = "8etf3478tgt4iych36gtr3ur"

@api_view(['POST'])
def RegisterView(request):
    serializer = UserSerializer(data=request.data)

    if serializer.is_valid():
        user = serializer.save()

        token = jwt.encode(
            {"user_id": user.id},
            secret,
            algorithm="HS256"
        )

        return Response({
            "message": "User Registered Successfully",
            "token": token
        })

    return Response(serializer.errors)


@api_view(['POST'])
def LoginView(request):

    email = request.data.get("email")
    password = request.data.get("password")

    user = UserModel.objects.filter(email=email).first()

    if user is None:
        return Response({"error": "User not found"}, status=404)

    if user.password != password:
        return Response({"error": "Invalid password"}, status=400)

    token = jwt.encode(
        {"user_id": user.id},
        secret,
        algorithm="HS256"
    )

    return Response({
        "message": "Login successful",
        "token": token,
        "user": user.id,
        "fullName": user.fullName,
    })
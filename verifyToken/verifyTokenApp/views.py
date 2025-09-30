import pandas as pd
from rest_framework.decorators import api_view, parser_classes,permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from rest_framework.parsers import MultiPartParser, FormParser
from .models import CrimeReport
from .serializers import RegisterSerializer, UserWithTokenSerializer, LoginSerializer,CrimeReportSerializer


# --- User Registration ---
@api_view(["POST"])
def register_user(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        user_with_token = UserWithTokenSerializer(user)
        return Response(user_with_token.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# --- User Login ---
@api_view(["POST"])
def login_user(request):
    serializer = LoginSerializer(data=request.data)
    if serializer.is_valid():
        return Response(serializer.validated_data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# --- Upload Excel as API ---

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def upload_file(request):
    if request.method == "POST" and request.FILES.get("excel_file"):
        excel_file = request.FILES["excel_file"]

        df = pd.read_excel(excel_file)

        for _, row in df.iterrows():
            CrimeReport.objects.create(
                user=request.user,  # 👈 link data to the logged-in user
                title=row["title"],
                description=row["description"],
                location=row["location"],
                date=row["date"]
            )

        return Response({"message": "Excel data uploaded successfully"})
    return Response({"error": "No file uploaded"}, status=400)


@api_view(["GET"])
@permission_classes([IsAuthenticated])   # 👈 only logged-in users
def list_crimes(request):
    crimes = CrimeReport.objects.filter(user=request.user).order_by("-date")  # 👈 only this user’s data
    serializer = CrimeReportSerializer(crimes, many=True)
    return Response(serializer.data)


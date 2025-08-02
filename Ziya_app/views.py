from rest_framework.decorators import api_view,permission_classes
from rest_framework.response import Response
from rest_framework import status
from .models import BasicDetails, PersonalDetails, BankDetails
from .serializers import BasicDetailsSerializer, PersonalDetailsSerializer, BankDetailsSerializer,DepartmentSerializer,DesignationSerializer



@api_view(['POST'])
def create_department(request):
    serializer = DepartmentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Department created successfully."}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def create_designation(request):
    serializer = DesignationSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Designation created successfully."}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def create_basic_details(request):
    serializer = BasicDetailsSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_basic_details(request):
    employees = BasicDetails.objects.all()
    serializer = BasicDetailsSerializer(employees, many=True)
    return Response(serializer.data)



@api_view(['POST'])
def create_personal_details(request):
    serializer = PersonalDetailsSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_personal_details(request):
    personal_details = PersonalDetails.objects.all()
    serializer = PersonalDetailsSerializer(personal_details, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def create_bank_details(request):
    serializer = BankDetailsSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def get_bank_details(request):
    bank_details=BankDetails.objects.all()
    serializer=BankDetailsSerializer(bank_details,many=True)
    return Response(serializer.data)
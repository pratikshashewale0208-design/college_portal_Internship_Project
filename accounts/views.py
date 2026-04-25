from django.contrib.auth.hashers import make_password, check_password
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Student, Faculty, Attendance, Marks
from .serializers import (
    StudentSerializer,
    LoginSerializer,
    AttendanceSerializer,
    MarksSerializer
)


# ===================== STUDENT LIST =====================
@api_view(['GET', 'POST'])
def student_list(request):

    if request.method == 'GET':
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():
            password = serializer.validated_data.get('password_hash')

            # FIX: store hashed password properly
            serializer.save(password_hash=make_password(password))

            return Response({
                "message": "Student created successfully",
                "data": serializer.data
            })

        return Response(serializer.errors)


# ===================== STUDENT DETAIL =====================
@api_view(['GET', 'PUT', 'DELETE'])
def student_detail(request, id):
    try:
        student = Student.objects.get(id=id)
    except Student.DoesNotExist:
        return Response({"error": "Student not found"})

    if request.method == 'GET':
        serializer = StudentSerializer(student)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = StudentSerializer(student, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({
                "message": "Updated successfully",
                "data": serializer.data
            })

        return Response(serializer.errors)

    if request.method == 'DELETE':
        student.delete()
        return Response({"message": "Deleted successfully"})


# ===================== LOGIN =====================
@api_view(['POST'])
def student_login(request):
    serializer = LoginSerializer(data=request.data)

    if serializer.is_valid():
        email = serializer.validated_data['email']
        password = serializer.validated_data['password']

        try:
            student = Student.objects.get(email=email)
        except Student.DoesNotExist:
            return Response({"error": "Invalid email"})

        # FIXED HERE 👇
        if check_password(password, student.password_hash):
            return Response({
                "message": "Login successful",
                "student_id": student.id
            })

        return Response({"error": "Invalid password"})

    return Response(serializer.errors)


# ===================== MARK ATTENDANCE =====================
@api_view(['POST'])
def mark_attendance(request):
    serializer = AttendanceSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            "message": "Attendance marked successfully",
            "data": serializer.data
        })

    return Response(serializer.errors)


# ===================== GET ATTENDANCE =====================
@api_view(['GET'])
def get_attendance(request):
    attendance = Attendance.objects.all()
    serializer = AttendanceSerializer(attendance, many=True)
    return Response(serializer.data)


# ===================== ADD MARKS =====================
@api_view(['POST'])
def add_marks(request):
    serializer = MarksSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            "message": "Marks added successfully",
            "data": serializer.data
        })

    return Response(serializer.errors)


# ===================== GET MARKS =====================
@api_view(['GET'])
def get_marks(request):
    marks = Marks.objects.all()
    serializer = MarksSerializer(marks, many=True)
    return Response(serializer.data)
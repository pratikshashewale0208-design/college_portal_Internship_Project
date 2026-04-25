from django.db import models


# ===================== STUDENT =====================
class Student(models.Model):
    id = models.AutoField(primary_key=True)
    roll_number = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    password_hash = models.CharField(max_length=255)

    BRANCH_CHOICES = [
        ('CSE', 'CSE'),
        ('ECE', 'ECE'),
        ('ME', 'ME'),
        ('CE', 'CE'),
        ('EE', 'EE'),
    ]
    branch = models.CharField(max_length=10, choices=BRANCH_CHOICES)

    semester = models.IntegerField()
    enrollment_year = models.IntegerField()
    dob = models.DateField()

    address = models.TextField()
    city = models.CharField(max_length=50)
    pincode = models.CharField(max_length=10)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


# ===================== FACULTY =====================
class Faculty(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    password_hash = models.CharField(max_length=255)

    DESIGNATION_CHOICES = [
        ('Professor', 'Professor'),
        ('Associate Prof', 'Associate Prof'),
        ('Assistant Prof', 'Assistant Prof'),
    ]

    DEPARTMENT_CHOICES = [
        ('CSE', 'CSE'),
        ('ECE', 'ECE'),
        ('ME', 'ME'),
        ('CE', 'CE'),
        ('EE', 'EE'),
    ]

    designation = models.CharField(max_length=50, choices=DESIGNATION_CHOICES)
    department = models.CharField(max_length=50, choices=DEPARTMENT_CHOICES)

    qualification = models.CharField(max_length=100)
    experience_years = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# ===================== ADMIN =====================
class Admin(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password_hash = models.CharField(max_length=255)

    ROLE_CHOICES = [
        ('SuperAdmin', 'SuperAdmin'),
        ('Admin', 'Admin'),
        ('Accountant', 'Accountant'),
    ]

    role = models.CharField(max_length=50, choices=ROLE_CHOICES)
    phone = models.CharField(max_length=15)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# ===================== ATTENDANCE =====================
class Attendance(models.Model):
    id = models.AutoField(primary_key=True)

    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE)

    class_date = models.DateField()

    STATUS_CHOICES = [
        ('PRESENT', 'PRESENT'),
        ('ABSENT', 'ABSENT'),
        ('LEAVE', 'LEAVE'),
    ]

    status = models.CharField(max_length=10, choices=STATUS_CHOICES)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.name} - {self.class_date} - {self.status}"


# ===================== MARKS =====================
class Marks(models.Model):
    id = models.AutoField(primary_key=True)

    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE)

    subject = models.CharField(max_length=100)

    theory_marks = models.IntegerField()
    practical_marks = models.IntegerField()

    total_marks = models.IntegerField()

    grade = models.CharField(max_length=5)

    semester = models.IntegerField()
    academic_year = models.CharField(max_length=20)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.name} - {self.subject}"
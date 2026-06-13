from django.db import models

class Faculty(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()

    def __str__(self):
        return self.name


class Student(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()

    def __str__(self):
        return self.name


class Course(models.Model):
    course_name=models.CharField(max_length=100)
    course_code=models.CharField(max_length=20)

    def __str__(self):
        return self.course_name


class Enrollment(models.Model):
    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    course=models.ForeignKey(Course,on_delete=models.CASCADE)


class Attendance(models.Model):
    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    status=models.CharField(max_length=20)


class Grade(models.Model):
    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    grade=models.CharField(max_length=5)

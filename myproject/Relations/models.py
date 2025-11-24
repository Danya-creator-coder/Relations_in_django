from django.db import models
from django.utils import timezone


class StudentGroup(models.Model):
    name = models.CharField(max_length=20, unique=True)
    slogan = models.CharField(max_length=255, blank=True)
    meeting_room = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.name


class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=120)
    student_card_number = models.CharField(max_length=50, unique=True)
    email = models.EmailField(unique=True)
    group = models.ForeignKey(StudentGroup, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class LibraryCard(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE)
    issue_date = models.DateField(default=timezone.now)
    expiration_date = models.DateField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Library Card #{self.id} for {self.student}"


class Literature(models.Model):
    title = models.CharField(max_length=255)
    genre = models.CharField(max_length=100)
    publish_date = models.DateField()
    publish_year = models.IntegerField()
    author = models.CharField(max_length=150, blank=True)
    isbn = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.title



class BookBorrowProcess(models.Model):
    library_card = models.ForeignKey(LibraryCard, on_delete=models.CASCADE)
    literature = models.ForeignKey(Literature, on_delete=models.CASCADE)
    borrow_date = models.DateTimeField(default=timezone.now)
    librarian_full_name = models.CharField(max_length=150)

    def __str__(self):
        return f"{self.library_card.student} took '{self.literature.title}'"

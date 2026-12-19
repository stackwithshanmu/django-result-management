from django.contrib.auth.hashers import check_password, identify_hasher, make_password
from django.db import models


def is_hashed(value):
    """True if `value` is already a Django password hash."""
    try:
        identify_hasher(value)
        return True
    except ValueError:
        return False


class AdminUser(models.Model):
    username = models.CharField(max_length=50, unique=True)
    # Stores a salted hash (PBKDF2), never the plain-text password
    password = models.CharField(max_length=128)

    class Meta:
        db_table = 'admin_user'

    def save(self, *args, **kwargs):
        # Hash the password if a plain-text value was assigned
        if self.password and not is_hashed(self.password):
            self.password = make_password(self.password)
        super().save(*args, **kwargs)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password)

    def __str__(self):
        return self.username


class StudentResult(models.Model):
    student_name    = models.CharField(max_length=100)
    date_of_birth   = models.DateField()
    register_number = models.CharField(max_length=20, unique=True)
    tamil_marks     = models.PositiveIntegerField()
    english_marks   = models.PositiveIntegerField()
    maths_marks     = models.PositiveIntegerField()
    physics_marks   = models.PositiveIntegerField()
    chemistry_marks = models.PositiveIntegerField()
    biology_marks   = models.PositiveIntegerField()
    total_marks     = models.IntegerField(default=0)
    percentage      = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    result_status   = models.CharField(max_length=4, default='')

    def save(self, *args, **kwargs):
        self.total_marks = (
            self.tamil_marks + self.english_marks +
            self.maths_marks + self.physics_marks +
            self.chemistry_marks + self.biology_marks
        )
        self.percentage = round((self.total_marks / 600) * 100, 2)
        marks = [
            self.tamil_marks, self.english_marks,
            self.maths_marks, self.physics_marks,
            self.chemistry_marks, self.biology_marks
        ]
        self.result_status = 'Pass' if all(m >= 35 for m in marks) else 'Fail'
        super().save(*args, **kwargs)

    def __str__(self):
        return self.register_number

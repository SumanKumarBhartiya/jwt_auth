from django.db import models
from utils.model_utils import BaseModel
from account.managers import UserManager
from django.contrib.auth.models import AbstractUser


class UserRole(BaseModel):
    """A model to store different roles of user"""

    role = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return str(self.role)

    class Meta:
        verbose_name_plural = "User roles"


class User(AbstractUser, BaseModel):
    """A custom user model"""

    username = None
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255, blank=True, default="")
    email = models.EmailField(max_length=255, unique=True)

    phone_number = models.CharField(max_length=20)
    avatar = models.CharField(max_length=510, blank=True, null=True)
    country = models.CharField(max_length=50, null=True)

    user_role = models.ForeignKey(
        UserRole, on_delete=models.SET_NULL, related_name="user_roles", blank=True, null=True
    )

    reset_password_token = models.CharField(max_length=200, blank=True, null=True)
    reset_password_token_expires_at = models.DateTimeField(blank=True, null=True)

    is_agreed_on_terms = models.BooleanField(default=False)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = UserManager()

    def __str__(self):
        return str(self.email)

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

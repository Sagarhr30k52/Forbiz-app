from django.contrib.auth.models import AbstractUser, BaseUserManager, Group, Permission
from django.db import models


class CustomUserManager(BaseUserManager):
    def create_user(
        self,
        email,
        first_name=None,
        last_name=None,
        password=None,
        mobile_number=None,
        **extra_fields
    ):
        """
        Create and return a regular user with an email, first name, last name, mobile number, and password.
        """
        if not email:
            raise ValueError("The Email field must be set")

        # Validate first_name and last_name for regular users
        if not extra_fields.get("is_superuser"):
            if not first_name:
                raise ValueError("The First Name field must be set")
            if not last_name:
                raise ValueError("The Last Name field must be set")

        email = self.normalize_email(email)
        user = self.model(
            email=email,
            first_name=first_name,
            last_name=last_name,
            mobile_number=mobile_number,
            **extra_fields
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(
        self, email, password=None, mobile_number=None, **extra_fields
    ):
        """
        Create and return a superuser with an email, mobile number, password, and all privileges.
        """
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)
        breakpoint()
        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")

        return self.create_user(
            email,
            password=password,
            first_name=None,  # Optional for superuser
            last_name=None,  # Optional for superuser
            mobile_number=mobile_number,
            **extra_fields
        )


class CustomUser(AbstractUser):
    first_name = models.CharField(max_length=150, null=True, blank=True)
    last_name = models.CharField(max_length=150, null=True, blank=True)
    email = models.EmailField(unique=True)
    mobile_number = models.CharField(
        max_length=15, unique=True, null=True, blank=True
    )

    groups = models.ManyToManyField(Group, related_name="custom_user_groups")
    user_permissions = models.ManyToManyField(
        Permission, related_name="custom_user_permissions"
    )

    objects = CustomUserManager()
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    def save(self, *args, **kwargs):
        if not self.username:
            self.username = self.email
        super(CustomUser, self).save(*args, **kwargs)

    def __str__(self):
        return self.username

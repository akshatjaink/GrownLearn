from django.contrib import admin
from .models import User, Student


class StudentInline(admin.StackedInline):
    model = Student
    extra = 0
    can_delete = False


class UserAdmin(admin.ModelAdmin):
    list_display = [
        "username",
        "get_full_name",
        "email",
        "is_student",
        "is_lecturer",
        "is_staff",
        "is_active",
        "last_login",
    ]
    search_fields = [
        "username",
        "first_name",
        "last_name",
        "email",
    ]
    list_filter = [
        "is_student",
        "is_lecturer",
        "is_staff",
        "is_active",
    ]
    inlines = [StudentInline]


admin.site.register(User, UserAdmin)

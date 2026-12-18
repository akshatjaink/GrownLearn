from django.contrib import admin
from .models import Program, Course, Upload


class CourseInline(admin.TabularInline):
    model = Course
    extra = 1
    fields = ["title", "code", "credit", "level", "semester", "year"]


class ProgramAdmin(admin.ModelAdmin):
    list_display = ["title", "summary"]
    search_fields = ["title"]
    inlines = [CourseInline]


class CourseAdmin(admin.ModelAdmin):
    list_display = ["title", "code", "program", "credit", "semester", "year"]
    list_filter = ["program", "semester", "level"]
    search_fields = ["title", "code"]


admin.site.register(Program, ProgramAdmin)
admin.site.register(Course, CourseAdmin)
admin.site.register(Upload)

from django.contrib import admin
from .models import (
    Org, Course, Semester, Subject, Chapter, Topic,
    Faculty, Student, Enrollment, Mark
)

@admin.register(Org)
class OrgAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'phone', 'created_at')
    search_fields = ('name', 'email')


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'org', 'code', 'duration_weeks', 'price', 'created_at')
    list_filter = ('org',)
    search_fields = ('title', 'code')


@admin.register(Semester)
class SemesterAdmin(admin.ModelAdmin):
    list_display = ('id', 'course', 'name', 'start_date', 'end_date', 'created_at')


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'course', 'semester', 'code', 'credits', 'created_at')


@admin.register(Chapter)
class ChapterAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'subject', 'order')


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'chapter', 'order')


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'email', 'org')


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'email', 'org')


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'student', 'course', 'semester', 'enrolled_on', 'active')


@admin.register(Mark)
class MarkAdmin(admin.ModelAdmin):
    list_display = ('id', 'enrollment', 'subject', 'mark', 'max_mark')

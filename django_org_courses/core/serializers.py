from rest_framework import serializers
from .models import (
    Org, Course, Semester, Subject, Chapter, Topic,
    Faculty, Student, Enrollment, Mark
)

class TopicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Topic
        fields = ['id', 'chapter', 'title', 'content', 'order', 'created_at']


class ChapterSerializer(serializers.ModelSerializer):
    topics = TopicSerializer(many=True, read_only=True)
    class Meta:
        model = Chapter
        fields = ['id', 'subject', 'title', 'order', 'created_at', 'topics']


class SubjectSerializer(serializers.ModelSerializer):
    chapters = ChapterSerializer(many=True, read_only=True)
    class Meta:
        model = Subject
        fields = ['id', 'course', 'semester', 'code', 'title', 'description', 'credits', 'created_at', 'chapters']


class SemesterSerializer(serializers.ModelSerializer):
    subjects = SubjectSerializer(many=True, read_only=True)
    class Meta:
        model = Semester
        fields = ['id', 'course', 'name', 'start_date', 'end_date', 'created_at', 'subjects']


class CourseSerializer(serializers.ModelSerializer):
    semesters = SemesterSerializer(many=True, read_only=True)
    subjects = SubjectSerializer(many=True, read_only=True)

    class Meta:
        model = Course
        fields = ['id', 'org', 'code', 'title', 'description', 'duration_weeks', 'price', 'created_at', 'semesters', 'subjects']


class OrgSerializer(serializers.ModelSerializer):
    courses = CourseSerializer(many=True, read_only=True)
    faculty = serializers.SerializerMethodField()
    students = serializers.SerializerMethodField()

    class Meta:
        model = Org
        fields = ['id', 'name', 'address', 'email', 'phone', 'created_at', 'courses', 'faculty', 'students']

    def get_faculty(self, obj):
        return [{'id': f.id, 'first_name': f.first_name, 'email': f.email} for f in obj.faculty.all()]

    def get_students(self, obj):
        return [{'id': s.id, 'first_name': s.first_name, 'email': s.email} for s in obj.students.all()]


class FacultySerializer(serializers.ModelSerializer):
    class Meta:
        model = Faculty
        fields = ['id', 'org', 'first_name', 'last_name', 'email', 'phone', 'hire_date', 'created_at']


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['id', 'org', 'first_name', 'last_name', 'email', 'phone', 'enrollment_date', 'created_at']


class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = ['id', 'student', 'course', 'semester', 'enrolled_on', 'active']


class MarkSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mark
        fields = ['id', 'enrollment', 'subject', 'mark', 'max_mark', 'created_at']

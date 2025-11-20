from rest_framework import viewsets, filters
from .models import (
    Org, Course, Semester, Subject, Chapter, Topic,
    Faculty, Student, Enrollment, Mark
)
from .serializers import (
    OrgSerializer, CourseSerializer, SemesterSerializer, SubjectSerializer,
    ChapterSerializer, TopicSerializer, FacultySerializer, StudentSerializer,
    EnrollmentSerializer, MarkSerializer
)
from rest_framework.pagination import PageNumberPagination

class StandardResultsSetPagination(PageNumberPagination):
    page_size = 12
    page_size_query_param = 'page_size'
    max_page_size = 200


class OrgViewSet(viewsets.ModelViewSet):
    queryset = Org.objects.all().order_by('-created_at')
    serializer_class = OrgSerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'email', 'phone']
    ordering_fields = ['name', 'created_at']


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.select_related('org').all().order_by('-created_at')
    serializer_class = CourseSerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'code', 'description']
    ordering_fields = ['title', 'created_at']


class SemesterViewSet(viewsets.ModelViewSet):
    queryset = Semester.objects.select_related('course').all()
    serializer_class = SemesterSerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name']
    ordering_fields = ['start_date', 'name']


class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.select_related('course','semester').all()
    serializer_class = SubjectSerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'code', 'description']
    ordering_fields = ['title']


class ChapterViewSet(viewsets.ModelViewSet):
    queryset = Chapter.objects.select_related('subject').all()
    serializer_class = ChapterSerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title']
    ordering_fields = ['order']


class TopicViewSet(viewsets.ModelViewSet):
    queryset = Topic.objects.select_related('chapter').all()
    serializer_class = TopicSerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'content']


class FacultyViewSet(viewsets.ModelViewSet):
    queryset = Faculty.objects.select_related('org').all()
    serializer_class = FacultySerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['first_name', 'last_name', 'email']
    ordering_fields = ['first_name']


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.select_related('org').all()
    serializer_class = StudentSerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['first_name', 'last_name', 'email']
    ordering_fields = ['first_name']


class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.select_related('student','course','semester').all()
    serializer_class = EnrollmentSerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['student__first_name', 'course__title']
    ordering_fields = ['enrolled_on']


class MarkViewSet(viewsets.ModelViewSet):
    queryset = Mark.objects.select_related('enrollment','subject').all()
    serializer_class = MarkSerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['enrollment__student__first_name', 'subject__title']
    ordering_fields = ['created_at']

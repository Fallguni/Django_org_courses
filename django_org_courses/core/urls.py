from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'orgs', views.OrgViewSet)
router.register(r'courses', views.CourseViewSet)
router.register(r'semesters', views.SemesterViewSet)
router.register(r'subjects', views.SubjectViewSet)
router.register(r'chapters', views.ChapterViewSet)
router.register(r'topics', views.TopicViewSet)
router.register(r'faculty', views.FacultyViewSet)
router.register(r'students', views.StudentViewSet)
router.register(r'enrollments', views.EnrollmentViewSet)
router.register(r'marks', views.MarkViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

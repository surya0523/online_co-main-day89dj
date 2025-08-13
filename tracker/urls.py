from django.urls import path
from .views import (
    CourseListCreateAPIView, CourseRetrieveUpdateDestroyAPIView,
    instructor_list_create
)

urlpatterns = [
    # Courses (CBV)
    path("courses/", CourseListCreateAPIView.as_view(), name="course-list-create"),
    path("courses/<int:pk>/", CourseRetrieveUpdateDestroyAPIView.as_view(), name="course-detail"),

    # Instructors (FBV)
    path("instructors/", instructor_list_create, name="instructor-list-create"),
]

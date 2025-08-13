from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Course, Instructor
from .serializers import CourseSerializer, InstructorSerializer

# ---- Courses (CBV) ----
class CourseListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = CourseSerializer

    def get_queryset(self):
        qs = Course.objects.select_related("instructor").all().order_by("-id")
        instructor_id = self.request.query_params.get("instructor_id")
        if instructor_id:
            qs = qs.filter(instructor_id=instructor_id)
        return qs


class CourseRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.select_related("instructor").all()
    serializer_class = CourseSerializer


# ---- Instructors (FBV) ----
@api_view(["GET", "POST"])
def instructor_list_create(request):
    if request.method == "GET":
        instructors = Instructor.objects.all().order_by("id")
        serializer = InstructorSerializer(instructors, many=True)
        return Response(serializer.data)

    if request.method == "POST":
        serializer = InstructorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
from django.http import JsonResponse

def home_view(request):
    return JsonResponse({"message": "Welcome to the Online Course Tracker API"})

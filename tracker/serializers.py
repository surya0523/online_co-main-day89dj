from rest_framework import serializers
from .models import Course, Instructor

class InstructorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Instructor
        fields = ["id", "name", "email", "bio"]


class CourseSerializer(serializers.ModelSerializer):
    total_lessons = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Course
        fields = ["id", "title", "description", "instructor", "lessons_count", "total_lessons", "created_at"]
        read_only_fields = ["id", "total_lessons", "created_at"]

    def get_total_lessons(self, obj):
        return obj.lessons_count

    # Validation: title not empty or whitespace
    def validate_title(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Title cannot be empty.")
        return value

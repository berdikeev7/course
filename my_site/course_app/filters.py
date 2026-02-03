from .models import Course
from django_filters.rest_framework import FilterSet

class CourseFilter(FilterSet):
    class Meta:
        model = Course
        fields = {
            'level': ['exact'],
            'price': ['gt', 'lt'],
        }
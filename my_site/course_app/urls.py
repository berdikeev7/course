from django.urls import path, include
from rest_framework import routers
from .views import (UserProfileView, CategoryListAPIView, CategoryDetailAPIView,
                        SubCategoryListAPIView, SubCategoryDetailAPIView, CourseListAPIView,
                         CourseDetailAPIView, LessonView, CertificateView, AssignmentView,
                         ExamView, QuestionsView, OptionView, ReviewView, ReviewCreateAPIView,
                        RegisterView, LoginView, LogoutView)


router = routers.SimpleRouter()
router.register(r'user', UserProfileView, basename='user'),
router.register(r'lesson', LessonView, basename='lesson'),
router.register(r'certificated', CertificateView, basename='certificated'),
router.register(r'assigment', AssignmentView, basename='assigment'),
router.register(r'exam', ExamView, basename='exam'),
router.register(r'question', QuestionsView, basename='question'),
router.register(r'option', OptionView, basename='option'),
router.register(r'review', ReviewView, basename='review'),


urlpatterns = [
    path('', include(router.urls)),
    path('register', RegisterView.as_view(), name='registrations'),
    path('login', LoginView.as_view(), name = 'login'),
    path('logout', LogoutView.as_view(), name = 'logout'),
    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('subcategory/', SubCategoryListAPIView.as_view(), name='subcategory_list'),
    path('subcategory/<int:pk>/', SubCategoryDetailAPIView.as_view(), name='subcategory_detail'),
    path('course/', CourseListAPIView.as_view(), name='course_list'),
    path('course/<int:pk>/', CourseDetailAPIView.as_view(), name='course_detail'),
    path('reviews/', ReviewCreateAPIView.as_view(), name='review_create'),
]
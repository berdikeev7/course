from .models import UserProfile, Category, SubCategory, Course, Lesson, Assignment, Exam
from modeltranslation.translator import TranslationOptions,register

@register(UserProfile)
class UserProfileTranslationOptions(TranslationOptions):
    fields = ('bio_teacher', )

@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name', )

@register(SubCategory)
class SubCategoryTranslationOptions(TranslationOptions):
    fields = ('subcategory_name', )

@register(Course)
class CourseTranslationOptions(TranslationOptions):
    fields = ('course_name', 'description')

@register(Assignment)
class AssignmentTranslationOptions(TranslationOptions):
    fields = ('as_title', 'description')

@register(Exam)
class ExamTranslationOptions(TranslationOptions):
    fields = ('exam_title', )

@register(Lesson)
class LessonTranslationOptions(TranslationOptions):
    fields = ('lesson_title', )
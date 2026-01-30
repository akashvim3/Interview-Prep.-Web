from django.contrib import admin
from .models import Profile, Question, Interview, InterviewResult

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone']
    search_fields = ['user__username', 'phone']

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['text', 'category', 'difficulty', 'created_at']
    list_filter = ['category', 'difficulty']
    search_fields = ['text']

@admin.register(Interview)
class InterviewAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'difficulty', 'duration', 'created_by']
    list_filter = ['category', 'difficulty']
    search_fields = ['title', 'description']
    filter_horizontal = ['questions']

@admin.register(InterviewResult)
class InterviewResultAdmin(admin.ModelAdmin):
    list_display = ['user', 'interview', 'score', 'status', 'completed_at']
    list_filter = ['status', 'interview']
    search_fields = ['user__username', 'interview__title']

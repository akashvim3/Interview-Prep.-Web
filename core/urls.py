from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('profile/change-password/', views.change_password, name='change_password'),
    path('interviews/', views.interview_list, name='interview_list'),
    path('interviews/<int:pk>/', views.interview_detail, name='interview_detail'),
    path('interviews/create/', views.create_interview, name='create_interview'),
    path('interviews/<int:pk>/edit/', views.edit_interview, name='edit_interview'),
    path('interviews/<int:pk>/delete/', views.delete_interview, name='delete_interview'),
    path('interviews/<int:pk>/start/', views.start_interview, name='start_interview'),
    path('interviews/<int:pk>/submit/', views.submit_interview, name='submit_interview'),
    path('interviews/<int:pk>/result/', views.interview_result, name='interview_result'),
    path('contact/', views.contact, name='contact'),
    path('api/interviews/<int:pk>/questions/', views.get_interview_questions, name='get_interview_questions'),
    path('api/interviews/<int:pk>/submit-answer/', views.submit_answer, name='submit_answer'),
    path('api/interviews/<int:pk>/complete/', views.complete_interview, name='complete_interview'),
    path('subscribe/', views.subscribe, name='subscribe'),
]
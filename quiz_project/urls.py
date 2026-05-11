from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    # Django admin
    path('admin/', admin.site.urls),

    #  Home page (IMPORTANT)
    path('', views.home, name='home'),

    # Auth
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),   # ✅ FIXED
    path('logout/', views.logout_view, name='logout'),

    # User dashboard
    path('dashboard/', views.dashboard, name='dashboard'),

    # Categories & quizzes
    path('category/<int:category_id>/', views.category_quizzes, name='category_quizzes'),

    # Quiz flow
    path('quiz/<int:quiz_id>/start/', views.start_quiz, name='start_quiz'),
    path('quiz/attempt/', views.attempt_quiz, name='attempt_quiz'),
    path('quiz/result/', views.quiz_result, name='quiz_result'),
    path('my-attempts/', views.my_attempts, name='my_attempts'),

    # Custom admin panel
    path('custom-admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('custom-admin/users/', views.admin_manage_users, name='admin_manage_users'),
    path('custom-admin/users/add/', views.admin_add_user, name='admin_add_user'),
    path('custom-admin/users/edit/<int:user_id>/', views.edit_user, name='edit_user'),
    path('custom-admin/users/delete/<int:user_id>/', views.delete_user, name='delete_user'),
    path('custom-admin/users/upload_csv/', views.upload_users_csv, name='upload_users_csv'),

    path('custom-admin/quizzes/', views.admin_manage_quizzes, name='admin_manage_quizzes'),
]
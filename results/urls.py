from django.urls import path
from . import views

urlpatterns = [
    # Admin pages
    path('',                    views.login_view,           name='login'),
    path('login/',              views.login_view,           name='login'),
    path('logout/',             views.logout_view,          name='logout'),
    path('dashboard/',          views.dashboard_view,       name='dashboard'),
    path('dashboard/saved/',    views.dashboard_saved,      name='dashboard_saved'),
    path('students/add/',       views.add_student,          name='add_student'),
    path('students/all/',       views.view_all_students,    name='view_all_students'),

    # Student result search pages
    path('result/',             views.student_result_search, name='result_search'),
    path('result/view/',        views.student_result_view,   name='result_view'),
]

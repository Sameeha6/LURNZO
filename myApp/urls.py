"""
URL configuration for lurnzo project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from myApp import views

urlpatterns = [
    path('login_get/',views.login_get),
    path('login_post/',views.login_post),

    path('course_get/',views.course_get),
    path('addCourse_get/',views.addCourse_get),
    path('addCourse_post/',views.addCourse_post),
    path('editCourse_get/<id>',views.editCourse_get),
    path('editCourse_post/',views.editCourse_post),
    path('deleteCourse/<id>',views.deleteCourse),

    path('portion_get/',views.portion_get),
    path('addPortion_get/',views.addPortion_get),
    path('addPortion_post/',views.addPortion_post),
    path('editPortion_get/<id>',views.editPortion_get),
    path('editPortion_post/',views.editPortion_post),
    path('deletePortion/<id>',views.deletePortion),

    path('subPortion_get/',views.subPortion_get),
    path('addSubPortion_get/',views.addSubPortion_get),
    path('addSubPortion_post/',views.addSubPortion_post),
    path('editSubPortion_get/<id>',views.editSubPortion_get),
    path('editSubPortion_post/',views.editSubPortion_post),
    path('deleteSubPortion/<id>',views.deleteSubPortion),

    path('task_get/',views.task_get),
    path('addTask_get/',views.addTask_get),
    path('addTask_post/',views.addTask_post),
    path('editTask_get/<id>',views.editTask_get),
    path('editTask_post/',views.editTask_post),
    path('deleteTask/<id>',views.deleteTask),

    path('score_get/',views.score_get),
    path('addScore_get/',views.addScore_get),
    path('addScore_post/',views.addScore_post),
    path('editScore_get/',views.editScore_get),
    path('editScore_post/',views.editScore_post),
    path('deleteScore/',views.deleteScore),




    path('review_get/',views.review_get),
    path('registeredUsers_get/',views.registeredUsers_get),
    path('registeredUsers_post/',views.registeredUsers_post),

    path('index_get/',views.index_get),

    path('changePassword_get/',views.changePassword_get),
    path('changePassword_post/',views.changePassword_post),

    path('forgetPassword_get/',views.forgetPassword_get),
    path('forgetPassword_post/',views.forgetPassword_post),

]

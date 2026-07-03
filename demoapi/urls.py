from django.contrib import admin

from django.urls import path, include

from .views import *

urlpatterns = [

    path('student/', StudentAPI.as_view()),
    # path('', home),
    # path('student/', post_student),
    # path('student/<id>', update_student),
    # path('delete/<id>', delete_student),
    path('book/', BookListAPIView.as_view()),
     path("book/<int:pk>/", BookListAPIView.as_view()),
    path('register/',RegisterAPIView.as_view()),
    path("todos/",TodoListCreateAPIView.as_view()),
    path("todos/<int:pk>/",TodoDetailAPIView.as_view())
]
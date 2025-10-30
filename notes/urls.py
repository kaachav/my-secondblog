from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    path('api/notes/<int:chapter_id>/', views.notes_list),
    path('api/note/update/<int:note_id>/', views.note_update),
    path('api/note/delete/<int:note_id>/', views.note_delete),
]


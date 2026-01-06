from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('upload/<int:assignment_id>/', views.upload_assignment, name='upload'),
    path('review/<int:submission_id>/', views.review_assignment, name='review'),
]
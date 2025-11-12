from django.urls import path

from django.shortcuts import redirect

from . import views

from .views import (
    EventListView, EventCreateView, EventEditView, EventDeleteView, EventDetailView
)

urlpatterns = [
    path('', views.EventListView.as_view(), name='event_list'),
    path('event/create/', views.EventCreateView.as_view(), name='event_create'),
    path('event/<int:pk>/edit/', views.EventEditView.as_view(), name='event_edit'),
    path('event/<int:pk>/delete/', EventDeleteView.as_view(), name='event_delete'),
    path('event/<int:pk>/', views.EventDetailView.as_view(), name='event_detail'),
]

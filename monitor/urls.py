from django.urls import path
from . import views

urlpatterns = [
    path('keywords/', views.KeywordListCreateView.as_view(), name='keyword-list'),
    path('flags/', views.FlagListView.as_view(), name='flag-list'),
    path('flags/<int:pk>/', views.FlagUpdateView.as_view(), name='flag-update'),
    path('scan/', views.ScanTriggerView.as_view(), name='scan-trigger'),
]
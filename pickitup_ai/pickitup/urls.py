from django.urls import path
from . import views

app_name = 'pickitup'  # This is important for URL namespacing

urlpatterns = [
    path('', views.index, name='index'),           # Home page
    path('report/', views.report_issue, name='report'),  # Report page
    path('track/', views.track_issue, name='track'),     # Track page
]
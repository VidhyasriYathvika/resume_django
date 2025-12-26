from django.urls import path
from .views import resume_view,download_portfolio

urlpatterns = [
    path('', resume_view, name='resume'),
    path('download-portfolio/', download_portfolio, name='download_portfolio'),
]


from django.urls import path
from . import views

urlpatterns = [
    path('', views.survey_list, name='survey_list'),
    path('<int:survey_id>/', views.take_survey, name='take_survey'),
    path('<int:survey_id>/results/', views.survey_results, name='survey_results'),
    path('thank-you/', views.thank_you, name='thank_you'),
]
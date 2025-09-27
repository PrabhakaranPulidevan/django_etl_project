from django.urls import path
import views

urlpatterns = [
    path('ex/', views.data_ex, name='my_view'),
]

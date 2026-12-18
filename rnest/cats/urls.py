from django.urls import path
from . import views

urlpatterns = [
    path('', views.cat_gallery, name='cat_gallery'),
    path('<int:cat_id>/', views.cat_detail, name='cat_detail'),
    path('add/', views.add_cat, name='add_cat'),
    path('<int:cat_id>/medications/add/', views.assign_medication, name='assign_medication'),
    path('<int:cat_id>/medical_history/add/', views.add_medical_record, name='add_medical_record'),
    path('medications/<int:med_id>/toggle/', views.toggle_medication, name='toggle_medication'),
    path('medications/<int:med_id>/delete/', views.delete_medication, name='delete_medication'),
    path('medications/<int:med_id>/edit/', views.edit_medication, name='edit_medication'),
    path('medical_history/<int:record_id>/delete/', views.delete_medical_record, name='delete_medical_record'),
    path('medical_history/<int:record_id>/edit/', views.edit_medical_record, name='edit_medical_record'),
    path('cats/<int:cat_id>/edit/', views.edit_cat, name='edit_cat'),
    path('cats/<int:cat_id>/delete/', views.delete_cat, name='delete_cat'),
    path('register/', views.register, name="register"),
]
from django.urls import path
from . import views

app_name = "realty"

urlpatterns = [
    path("", views.catalog_view, name="catalog"),
    path("property/<int:pk>/", views.property_detail_view, name="property_detail"),
    path("property/<int:pk>/edit/", views.property_edit_view, name="property_edit"),
    path("crm/", views.crm_dashboard_view, name="crm_dashboard"),
]
from django.urls import path,include
from . import views

app_name = "dashboard"

urlpatterns = [
    path("",views.AdminDashboardView.as_view(), name="admin_dashboard"),
    path("tags/",views.DashboardTagListView.as_view(), name="dashboard_tags"),
    path("tags/create/",views.AdminTagCreateView.as_view(), name="tags_create"),
    path("tags/update/<int:pk>/",views.AdminTagUpdateView.as_view(), name="tags_update"),
    path("tags/delete/<int:pk>/",views.AdminTagDeleteView.as_view(), name="tags_delete"),
    path("category/",views.DashboardCategoryListView.as_view(), name="dashboard_category"),
    path("category/create/",views.AdminCategoryCreateView.as_view(), name="category_create"),
]
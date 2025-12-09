from django.urls import path,include
from . import views

app_name = "dashboard"

urlpatterns = [
    path("",views.AdminDashboardView.as_view(), name="admin_dashboard"),
    path("post/create/",views.AdminPostCreateview.as_view(),name="post_create"),
    path("post/update/<int:pk>/",views.AdminPostUpdateView.as_view(),name="post_update"),
    path("post/delete/<int:pk>/",views.AdminPostDeleteView.as_view(),name="delete_post"),
    path("draft/post/",views.AdminDraftPostView.as_view(),name="draft_post"),
    path("tags/",views.DashboardTagListView.as_view(), name="dashboard_tags"),
    path("tags/create/",views.AdminTagCreateView.as_view(), name="tags_create"),
    path("tags/update/<int:pk>/",views.AdminTagUpdateView.as_view(), name="tags_update"),
    path("tags/delete/<int:pk>/",views.AdminTagDeleteView.as_view(), name="tags_delete"),
    path("category/",views.DashboardCategoryListView.as_view(), name="dashboard_category"),
    path("category/create/",views.AdminCategoryCreateView.as_view(), name="category_create"),
    path("category/update/<int:pk>/",views.AdminCategoryUpdateVoew.as_view(),name="category_update"),
    path("category/delete/<int:pk>/",views.AdminCategoryDeleteView.as_view(),name="delete_category")
]
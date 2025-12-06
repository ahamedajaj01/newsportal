from django.urls import path
from . import views

urlpatterns = [
    path('',views.HomeView.as_view(),name = "home"),
    path('post-list/',views.PostListView.as_view(),name = "post-list"),
    path('post-by-category/<int:category_id>/', views.PostByCategoryView.as_view(), name='post_by_category'),
    path('post-by-tag/<int:tag_id>/', views.PostByTagView.as_view(), name='post_by_tag'),
    path('post-detail/<int:pk>/',views.PostDetailView.as_view(),name = "post_detail"),
    path("news/all/categories/",views.CategoriesView.as_view(),name="all_categories"),
    path("news/all/tags/",views.TagsView.as_view(),name="all_tags"),
    path("contact/",views.ContactCreateView.as_view(),name="contact"),
    path("about/",views.AboutView.as_view(),name="about"),
    path("newsletter/",views.NewsLetterView.as_view(),name="newsletter"),
    path("search/",views.PostSearchView.as_view(),name="search"),
    
]
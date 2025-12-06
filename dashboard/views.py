from django.shortcuts import render, redirect
from django.urls import reverse,reverse_lazy
from django.contrib.auth.mixins import UserPassesTestMixin
from django.views.generic import ListView, UpdateView, CreateView, View
from newspaper.models import Post, Tag, Category

# Create your views here.
class StaffRequiredMixin(UserPassesTestMixin):
    """Allow only staff users (admin) to access dashboard views."""
    def test_func(self):
        return self.request.user.is_staff

    def handle_no_permission(self):
        return redirect("/")

# This view loads data from the Post model
class AdminDashboardView(StaffRequiredMixin,ListView):
    model = Post
    template_name = "dashboard/post_list.html"
    context_object_name = "posts"

# =============== for Tag ===============
class DashboardTagListView(StaffRequiredMixin,ListView):
    model = Tag
    template_name = "dashboard/right/tags.html"
    context_object_name = "tags"

class AdminTagCreateView(StaffRequiredMixin,CreateView):
    model = Tag
    fields = ["name"]
    template_name = "dashboard/right/tag_create.html"
    success_url = reverse_lazy("dashboard:dashboard_tags")

class AdminTagDeleteView(StaffRequiredMixin,View):
    def get(self,request,pk):
        tag = Tag.objects.get(pk=pk)
        tag.delete()
        return redirect("dashboard:dashboard_tags")

class AdminTagUpdateView(StaffRequiredMixin,UpdateView):
    model =Tag
    fields = ["name"]
    template_name = "dashboard/right/tag_create.html"
    success_url = reverse_lazy("dashboard:dashboard_tags")


# =============== for Category ===============
class DashboardCategoryListView(StaffRequiredMixin,ListView):
    model = Category
    template_name = "dashboard/right/category.html"
    context_object_name = "categories"

class AdminCategoryCreateView(StaffRequiredMixin,CreateView):
    model = Category
    fields = "__all__"
    template_name = "dashboard/right/category_create.html"
    success_url = reverse_lazy("dashboard:dashboard_category")

class AdminCategoryDeleteView(StaffRequiredMixin,View):
    def get(self,request,pk):
        category = Category.objects.get(pk=pk)

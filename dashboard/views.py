from django.utils import timezone
from django.shortcuts import render, redirect
from django.urls import reverse,reverse_lazy
from django.contrib.auth.mixins import UserPassesTestMixin
from django.views.generic import ListView, UpdateView, CreateView, View, DeleteView
from newspaper.models import Post, Tag, Category
from .forms import PostForm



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
    template_name = "dashboard/right/post_list.html"
    context_object_name = "posts"

    def get_queryset(self):
        return Post.objects.filter(published_at__isnull=False,status="active").order_by("-created_at")

class AdminPostCreateview(StaffRequiredMixin,CreateView):
    model = Post
    form_class = PostForm
    template_name="dashboard/right/post_create.html"
    success_url = reverse_lazy("dashboard:admin_dashboard")
    
    def form_valid(self, form):
        post = form.save(commit=False)
        # Set status to 'active' for all posts
        post.status = "active"
        
        # Publish immediately if Publish button was clicked
        if "publish" in self.request.POST:
            post.published_at = timezone.now()
        else:
            # Save as draft (published_at remains None)
            post.published_at = None
        
        post.save()
        form.save_m2m()  # Save many-to-many relationships (tags)
        form.instance = post
    
        return super().form_valid(form)  
   

class AdminDraftPostView(StaffRequiredMixin,ListView):
    model = Post
    template_name = "dashboard/right/draft_post.html"
    context_object_name = "draft_posts"

    def get_queryset(self):
        return Post.objects.filter(published_at__isnull=True,status="active").order_by("-created_at")

class AdminPostUpdateView(StaffRequiredMixin,UpdateView):
    model = Post
    form_class = PostForm
    template_name = "dashboard/right/post_edit.html"
    success_url = reverse_lazy("dashboard:admin_dashboard")

    def form_valid(self,form):  
        post= form.save(commit=False)
        # Ensure status is 'active'
        post.status = "active"
        
        # If user clicked "Publish"
        if "publish" in self.request.POST:
            if not post.published_at:
                post.published_at = timezone.now()
        
        post.save()
        form.save_m2m()  # Save many-to-many relationships (tags)
        form.instance = post
     # Redirect based on button clicked
        if post.published_at:
                        return redirect("dashboard:admin_dashboard")
        return redirect("dashboard:draft_post")
    
class AdminPostDeleteView(StaffRequiredMixin,DeleteView):
    model = Post
    template_name = "dashboard/right/confirm_delete.html"
    success_url = reverse_lazy("dashboard:admin_dashboard")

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
        category.delete()
        return redirect("dashboard:dashboard_category")

class AdminCategoryUpdateVoew(StaffRequiredMixin,UpdateView):
    model = Category
    fields = ["name","icon","description"]
    template_name= "dashboard/right/category_create.html"
    success_url = reverse_lazy("dashboard:dashboard_category")

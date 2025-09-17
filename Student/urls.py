# from django.contrib import admin
from django.urls import path, re_path
from . import views
from django.shortcuts import redirect

# def redirect_home(request, *args, **kwargs):
#     return redirect("home")

urlpatterns = [
    path("index/", views.index, name='index'),
    path("login/", views.login_view, name='login'),
    path("logout/", views.logout_view, name='logout'),
    path("", views.register_view, name='registration'),
    path("home/", views.home_view, name='home'),
    path("admin-dashboard/", views.admin_dashboard_view, name='admin_dashboard'),
    path("edit-users/<int:id>/", views.edit_users_view, name='edit_users'),
    path("delete-users/<int:id>/", views.delete_users_view, name='delete_users'),
    path("user-details/<int:id>/", views.user_details_view, name='user_details'),
    # re_path(r"^.*$", redirect_home),
]


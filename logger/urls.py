from django.urls import path
from . import views


urlpatterns = [
    path("", views.index, name="index"),
    path("register", views.register, name="register"),
    path("trigger", views.trigger, name="trigger"),
    path("loggingout", views.loggingout, name="loggingout"),
    path("logout_view", views.logout_view, name="logout_view"), 
    path("login_view", views.login_view, name="login_view"), 
    path("newproject", views.newproject, name="newproject"), 
    path("download/<str:link>", views.download, name="download"),
    path("<str:user>/viewprojects", views.viewprojects, name="viewprojects"),
    path("<str:user>/all_errors", views.all_errors, name="all_errors"),
    path("<str:user>/unresolved_errors", views.unresolved_errors, name="unresolved_errors"),
    path("<str:user>/resolved_errors", views.resolved_errors, name="resolved_errors"),
    path("<str:error_id>/detail", views.detail, name="detail"),
    path("<str:error_id>/update_viewed", views.update_viewed, name="update_viewed"),
    path("<str:error_id>/update_status", views.update_status, name="update_status"),
    path("<str:error_id>/update_read", views.update_read, name="update_read"), 
    path("<str:error_id>/detail_line", views.detail_line, name="detail_line")
] 
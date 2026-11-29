from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("education/", views.education, name="education"),
    path("skills/", views.skills, name="skills"),
    path("projects/", views.projects, name="projects"),
    path("experience/", views.experience, name="experience"),
    path("certificates/", views.certificates, name="certificates"),
    path("contact/", views.contact, name="contact"),

    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    path("dashboard/", views.dashboard, name="dashboard"),
    path("dashboard/profile/", views.profile_edit, name="profile_edit"),

    path("dashboard/<str:kind>/", views.manage, name="manage"),
    path("dashboard/<str:kind>/add/", views.edit_item, name="add_item"),
    path(
        "dashboard/<str:kind>/<int:pk>/edit/",
        views.edit_item,
        name="edit_item",
    ),
    path(
        "dashboard/<str:kind>/<int:pk>/delete/",
        views.delete_item,
        name="delete_item",
    ),

    path(
        "db-media/<path:path>",
        views.database_media,
        name="database_media",
    ),
]
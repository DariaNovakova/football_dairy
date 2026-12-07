from django.contrib.auth import views as auth_views
from django.urls import path

from web import views, views_activities, views_journal

urlpatterns = [
    path("", views.diary, name="diary"),
    path("prihlaseni/", auth_views.LoginView.as_view(template_name="web/login.html"), name="login"),
    path("odhlaseni/", auth_views.LogoutView.as_view(), name="logout"),
    path("aktivity/", views_activities.activity_list, name="activity_list"),
    path("aktivity/nova/", views_activities.activity_edit, name="activity_new"),
    path("aktivity/<int:pk>/", views_activities.activity_detail, name="activity_detail"),
    path("aktivity/<int:pk>/upravit/", views_activities.activity_edit, name="activity_edit"),
    path("denik/novy-zapis/", views_journal.journal_new, name="journal_new"),
]

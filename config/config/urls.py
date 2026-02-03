from django.contrib import admin
from django.urls import path
from Home.views import (
    TaskListCreateAPI,
    TaskDetailAPI,
    register_api,
    login_api,
    logout_api,
)

urlpatterns = [
    path('admin/', admin.site.urls),

    path("api/register/", register_api),
    path("api/login/", login_api),
    path("api/logout/", logout_api),

    path("api/tasks/", TaskListCreateAPI.as_view()),
    path("api/tasks/<int:pk>/", TaskDetailAPI.as_view()),
]

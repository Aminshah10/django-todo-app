from django.urls import path

from .views import (
    about,
    create_task,
    delete_task,
    get_all_tasks,
    toggle_task,
    update_task,
)

urlpatterns = [
    path("", get_all_tasks, name="home"),
    path("about/", about, name="about"),
    path("create_task/", create_task, name="create_task"),
    path("delete/<int:task_id>/", delete_task, name="delete_task"),
    path("update/<int:task_id>/", update_task, name="update_task"),
    path("toggle-task/<int:task_id>/", toggle_task, name="toggle_task"),
]

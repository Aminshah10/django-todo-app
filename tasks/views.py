from datetime import timedelta

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import F
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import CreateTaskForm, UpdateTaskForm
from .models import Task


def about(request):
    return render(request, "about.html")


def get_all_tasks(request):

    if not request.user.is_authenticated:
        return render(request, "home.html", {
            "tasks": [],
            "upcoming_deadlines": [],
        })

    # Sort tasks
    sort_by = request.GET.get("sort", "created")

    tasks = Task.objects.filter(user=request.user)

    if sort_by == "deadline":
        tasks = tasks.order_by(
            F("deadline").asc(nulls_last=True)
        )
    else:
        tasks = tasks.order_by("-created_at")

    # Upcoming deadlines
    today = timezone.localdate()
    tomorrow = today + timedelta(days=1)

    upcoming_deadlines = Task.objects.filter(
        user=request.user,
        deadline__date__range=[today, tomorrow],
        is_done=False
    ).order_by("deadline")

    return render(request, "home.html", {
        "tasks": tasks,
        "upcoming_deadlines": upcoming_deadlines,
    })
    
@login_required
def toggle_task(request, task_id):
    if request.method == "POST":
        task = get_object_or_404(
            Task,
            id=task_id,
            user=request.user
        )

        task.is_done = not task.is_done
        task.save(update_fields=["is_done"])

        return redirect("home")

@login_required
def create_task(request):
    if request.method == "POST":
        form = CreateTaskForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            Task.objects.create(
                user=request.user,
                title=cd["title"],
                description=cd["description"],
                is_done=cd["is_done"],
                deadline=cd["deadline"],
            )
            messages.success(request, "Task created successfully!.")
            return redirect("home")
    else:
        form = CreateTaskForm()
    return render(request, "create_task.html", {"form": form})


@login_required
def delete_task(request, task_id):

    task = get_object_or_404(Task, id=task_id, user=request.user)

    task.delete()

    messages.success(request, "Task deleted successfully!")
    return redirect("home")


@login_required
def update_task(request, task_id):

    task = get_object_or_404(Task, id=task_id, user=request.user)

    if request.method == "POST":
        form = UpdateTaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            messages.success(request, "Task updated successfully!")
            return redirect("home")

    else:
        form = UpdateTaskForm(instance=task)

    return render(request, "update.html", {"form": form})

from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone
from tasks.models import Task


@login_required
def dashboard(request):

    tasks = Task.objects.filter(user=request.user)

    total_tasks = tasks.count()

    completed_tasks = tasks.filter(is_done=True).count()

    pending_tasks = tasks.filter(is_done=False).count()

    overdue_tasks = tasks.filter(deadline__lt=timezone.now(), is_done=False).count()

    completion_rate = 0

    if total_tasks > 0:
        completion_rate = round(completed_tasks / total_tasks * 100, 2)

    recent_tasks = tasks.order_by("-created_at")[:5]

    context = {
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "pending_tasks": pending_tasks,
        "overdue_tasks": overdue_tasks,
        "completion_rate": completion_rate,
        "recent_tasks": recent_tasks,
    }

    return render(request, "dashboard.html", context)

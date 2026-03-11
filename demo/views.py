from datetime import date

from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render

from .models import Todo


def _parse_due_date(value: str) -> date:
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError):
        return date.today()


def todo_list(request: HttpRequest) -> HttpResponse:
    todos = Todo.objects.all()
    return render(request, "demo/todo_list.html", {"todos": todos})


def todo_create(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        task = request.POST.get("task", "").strip()
        priority = request.POST.get("priority", "low")
        due_date = _parse_due_date(request.POST.get("due_date", ""))
        status = request.POST.get("status", "pending")

        if task:
            Todo.objects.create(
                task=task,
                priority=priority,
                due_date=due_date,
                status=status,
            )
            return redirect("demo:todo_list")

    context = {
        "priorities": Todo.PRIORITY_CHOICES,
        "statuses": Todo.STATUS_CHOICES,
    }
    return render(request, "demo/todo_form.html", context)


def todo_edit(request: HttpRequest, todo_id: int) -> HttpResponse:
    todo = get_object_or_404(Todo, id=todo_id)

    if request.method == "POST":
        task = request.POST.get("task", "").strip()
        priority = request.POST.get("priority", todo.priority)
        due_date = _parse_due_date(request.POST.get("due_date", str(todo.due_date)))
        status = request.POST.get("status", todo.status)

        if task:
            todo.task = task
            todo.priority = priority
            todo.due_date = due_date
            todo.status = status
            todo.save()
            return redirect("demo:todo_list")

    context = {
        "todo": todo,
        "priorities": Todo.PRIORITY_CHOICES,
        "statuses": Todo.STATUS_CHOICES,
        "is_edit": True,
    }
    return render(request, "demo/todo_form.html", context)


def todo_delete(request: HttpRequest, todo_id: int) -> HttpResponse:
    todo = get_object_or_404(Todo, id=todo_id)

    if request.method == "POST":
        todo.delete()
        return redirect("demo:todo_list")

    return render(request, "demo/todo_delete.html", {"todo": todo})


def todo_list_json(request: HttpRequest) -> JsonResponse:
    todos = Todo.objects.values("id", "task", "priority", "due_date", "status", "created_at")
    return JsonResponse(list(todos), safe=False)

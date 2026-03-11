from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404

from .models import Todo
# Create your views here.
def todo_list(request):
    tasks = Todo.objects.all().order_by('-id')
    context = {
        'tasks':tasks
    }
    return render(request, 'todos.html', context)

def single_todo(request, id):
    todo = get_object_or_404(Todo, id=id)
    # todo.task = "This is a modified Task"
    # todo.save()
    return HttpResponse(todo.task)

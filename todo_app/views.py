from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .models import Todo

# Create your views here.
# Read - Display all task

def todo_list(request):
    todos = Todo.objects.all()  #fetch all the records from the db
    context ={
        'todos':todos
    }
    # return render(request, 'todo_list.html',{'todos':todos })
    return render(request, 'todo_list.html',context)


#creating a todo
def todo_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
    
        #create todo objects to save in db
        Todo.objects.create(
            title=title,
            description=description
        )
        #return to the todo list
        return redirect('todo_list')
        
    return render(request, 'todo_form.html')

#update a todo or editing the todo
def todo_update(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    if request.method == 'POST':
        todo.title = request.POST.get('title')
        todo.description = request.POST.get('description')
        todo.completed = request.POST.get('completed') == 'on'
        todo.save()
        return redirect('todo_list')
    return render(request, 'todo_form.html',{'todo':todo})

#delete a todo
def todo_delete(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    todo.delete()
    return redirect('todo_list')
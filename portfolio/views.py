from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Project
from .forms import ProjectForm

# Create your views here.
@login_required
def dashboard(request):
    projects = Project.objects.filter(user = request.user)
    return render(request,'portfolio/dashboard.html',{'projects':projects})

@login_required
def add_project(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            project = form.save(commit=False)
            project.user = request.user
            project.save()
            return redirect('dashboard')
    else:
        form = ProjectForm()
    return render(request, 'portfolio/add_project.html', {'form': form})

@login_required
def delete_project(request,pk):
    project = get_object_or_404(Project,pk = pk,user = request.user)
    project.delete()
    return redirect('dashboard')

    




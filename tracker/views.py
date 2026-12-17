import json
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import GeoTask


def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'tracker/home.html')


def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


@login_required
def dashboard(request):
    users = User.objects.all()
    return render(request, 'tracker/dashboard.html', {'users': users})


@login_required
def task_list_create(request):
    if request.method == 'GET':
        tasks = GeoTask.objects.filter(assigned_to=request.user, status='ACTIVE').order_by('-created_at')
        data = [
            {
                'id': t.id,
                'title': t.title,
                'place_name': t.place_name,
                'latitude': t.latitude,
                'longitude': t.longitude,
                'radius_meters': t.radius_meters,
                'created_by_username': t.created_by.username,
            }
            for t in tasks
        ]
        return JsonResponse(data, safe=False)

    if request.method == 'POST':
        body = json.loads(request.body)
        assigned_user = get_object_or_404(User, id=body.get('assigned_to'))
        task = GeoTask.objects.create(
            title=body['title'],
            place_name=body['place_name'],
            created_by=request.user,
            assigned_to=assigned_user,
            latitude=float(body['latitude']),
            longitude=float(body['longitude']),
            radius_meters=int(body.get('radius_meters', 200)),
        )
        return JsonResponse({'id': task.id, 'status': 'created'}, status=201)


@login_required
def complete_task(request, task_id):
    if request.method == 'POST':
        task = get_object_or_404(GeoTask, id=task_id)
        task.status = 'COMPLETED'
        task.save()
        return JsonResponse({'status': 'completed'})

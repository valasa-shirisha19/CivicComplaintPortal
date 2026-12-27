
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import ComplaintForm
from .models import Complaint


def home(request):
    return render(request, 'pages/home.html')


@login_required
def dashboard(request):
    complaints = Complaint.objects.filter(citizen=request.user)
    return render(request, 'pages/dashboard.html', {'complaints': complaints})


@login_required
def register_complaint(request):
    if request.method == 'POST':
        form = ComplaintForm(request.POST)
        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.citizen = request.user
            complaint.save()
            return redirect('dashboard')
    else:
        form = ComplaintForm()

    return render(request, 'pages/register_complaint.html', {'form': form})


@login_required
def track_complaint(request):
    complaint_id = request.GET.get('id', '').strip()
    complaints = Complaint.objects.filter(citizen=request.user)
    complaint = complaints.filter(id=complaint_id).first() if complaint_id.isdigit() else None
    return render(request, 'pages/track_complaint.html', {
        'complaints': complaints,
        'complaint': complaint,
    })


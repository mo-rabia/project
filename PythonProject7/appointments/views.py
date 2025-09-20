from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from .models import Appointment
from django.contrib.auth.decorators import login_required


@login_required
def doctor_list(request):
	doctors = User.objects.filter(is_staff=False, is_superuser=False)
	return render(request, 'appointments/doctor_list.html', {'doctors': doctors})


@login_required
def create_appointment(request, doctor_id):
	doctor = get_object_or_404(User, id=doctor_id)

	if request.method == 'POST':
		date = request.POST['date']
		time = request.POST['time']
		clinic = request.POST['clinic']

		Appointment.objects.create(
			doctor=doctor,
			patient=request.user,
			clinic=clinic,
			date=date,
			time=time
		)
		return redirect('appointment_list')

	return render(request, 'appointments/create_appointment.html', {'doctor': doctor})


@login_required
def appointment_list(request):
	appointments = Appointment.objects.filter(patient=request.user)
	return render(request, 'appointments/appointment_list.html', {'appointments': appointments})

from django.shortcuts import render, redirect
from .forms import AppointmentForm
from django.contrib.auth.decorators import login_required

@login_required
def appointment_create(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = request.user
            appointment.save()
            return redirect('appointment_list')
    else:
        form = AppointmentForm()
    return render(request, 'appointments/appointment_create.html', {'form': form})
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView
from .models import Appointment
from django.urls import reverse_lazy

class AppointmentCreateView(LoginRequiredMixin, CreateView):
    model = Appointment
    fields = ['doctor', 'clinic', 'date', 'time']
    template_name = 'appointments/appointment_form.html'
    success_url = reverse_lazy('appointment_list')

    def form_valid(self, form):
        form.instance.patient = self.request.user
        return super().form_valid(form)

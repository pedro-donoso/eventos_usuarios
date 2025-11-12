from django.views.generic import CreateView, UpdateView, DetailView, ListView, DeleteView

from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin

from .models import Event

from django.urls import reverse_lazy


class EventListView(LoginRequiredMixin, ListView):
    model = Event
    template_name = 'eventos/event_list.html'   
    context_object_name = 'events'
    login_url = '/accounts/login/'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        context['is_asistente'] = user.groups.filter(name='Asistente').exists()
        context['is_organizador'] = user.groups.filter(name='Organizador').exists()
        context['is_admin'] = user.groups.filter(name='Administrador').exists() or user.is_superuser
        return context
    
    def get_queryset(self):
        user = self.request.user
        # Si es administrador, ve todos los eventos
        if user.groups.filter(name='Administrador').exists() or user.is_superuser:
            return Event.objects.all()
        # Si es organizador, ve solo los eventos que creó
        if user.groups.filter(name='Organizador').exists():
            return Event.objects.filter(owner=user)
        # Si es asistente, ve solo los eventos donde está registrado
        if user.groups.filter(name='Asistente').exists():
            return Event.objects.filter(attendees=user)
        # Por defecto si no está en ningún grupo, no ve nada
        return Event.objects.none()
    

class EventCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Event
    fields = ['title', 'description', 'date', 'is_private']
    permission_required = 'eventos.add_event'
    template_name = 'eventos/event_create.html'
    
    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)
    

class EventEditView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Event
    fields = ['title', 'description', 'date', 'is_private']
    permission_required = 'eventos.change_event'
    template_name = 'eventos/event_edit.html'
    

class EventDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Event
    permission_required = 'eventos.delete_event'
    template_name = 'eventos/event_delete.html'
    success_url = reverse_lazy('event_list')


class EventDetailView(DetailView):
    model = Event
    template_name = 'eventos/event_detail.html'


from django.urls import reverse

from django.db import models

from django.contrib.auth.models import User


class Event(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    date = models.DateField()  # ← Cambia de DateTimeField a DateField
    is_private = models.BooleanField(default=False)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="owned_events")
    attendees = models.ManyToManyField(User, related_name="attended_events", blank=True)
    
    def get_absolute_url(self):
        return reverse('event_detail', args=[str(self.pk)])


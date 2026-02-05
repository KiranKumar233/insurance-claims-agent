from django.db import models

# Create your models here.
class Claim(models.Model):
    policy_number = models.CharField(max_length=100, blank=True, null=True)
    insured_name = models.CharField(max_length=200, blank=True, null=True)
    date_of_loss = models.DateField(blank=True, null=True)
    location = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    claim_type = models.CharField(max_length=50, blank=True, null=True)
    estimated_damage = models.FloatField(blank=True, null=True)
    route = models.CharField(max_length=50)
    reasoning = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Claim {self.policy_number}"
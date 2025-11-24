from django.db import models

# Create your models here.
class player(models.Model):
    p_id = models.AutoField(primary_key=True)
    p_jersey_no = models.IntegerField()
    p_name = models.CharField(max_length=100)
    runs = models.IntegerField()
    wickets = models.IntegerField()
    tname = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.p_name} ({self.tname})"
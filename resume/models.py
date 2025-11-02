from django.db import models
class CV(models.Model):
    # معلومات شخصية
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    job_title = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    address = models.CharField(max_length=255)
    profile = models.TextField(blank=True, null=True)
    class Meta:
        app_label = 'resume'

    # المهارات واللغات والهوايات
    skills = models.TextField(blank=True, null=True)
    languages = models.TextField(blank=True, null=True)
    interests = models.TextField(blank=True, null=True)

    # صورة شخصية
    photo = models.ImageField(upload_to='photos/', blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

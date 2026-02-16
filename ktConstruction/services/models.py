from django.db import models


class Service(models.Model):
    name_serv = models.CharField(max_length = 30, default = 'Non définie')
    category = models.ForeignKey('Category', on_delete=models.CASCADE)
    description_serv = models.TimeField()
    image_serv = models.ImageField(upload_to='serviceimage/', null=True, blank=True)
    serv_created_at = models.DateTimeField(blank=True, null=True, auto_now_add=True, verbose_name="Date d'ajout")
    serv_updated_at = models.DateTimeField(blank=True, null=True, auto_now=True, verbose_name="Date de mise a jour")

    def __str__(self):
        return self.name_serv
    

class Realisation(models.Model):
    name = models.CharField(max_length = 30, default = 'Non définie')
    description = models.TimeField()
    image = models.ImageField(upload_to='serviceimage/', null=True, blank=True)
    illustration_video = models.CharField(max_length=1000, blank=True, null=True, verbose_name="lien de la vidéo d'illustration")
    date_real =models.DateField(blank=True, null=True, verbose_name="Date de lancement et de fin")
    created_at = models.DateTimeField(blank=True, null=True, auto_now_add=True, verbose_name="Date d'ajout")
    updated_at = models.DateTimeField(blank=True, null=True, auto_now=True, verbose_name="Date de mise a jour")

    def __str__(self):
        return self.name
    

class Category(models.Model):
    name_cat = models.CharField(max_length = 30, default = 'Non définie')
    image_cat = models.ImageField(upload_to='serviceimage/', null=True, blank=True)
    description_cat = models.TimeField()

    def __str__(self):
        return self.name_cat
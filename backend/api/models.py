from django.db import models

class Tramite(models.Model):
    ESTADOS = [
        ('Pendiente', 'Pendiente'),
        ('En Proceso', 'En Proceso'),
        ('Finalizado', 'Finalizado'),
    ]

    id_tramite = models.CharField(max_length=20, unique=True, blank=True)
    tipo_tramite = models.CharField(max_length=255)
    dependencia_responsable = models.CharField(max_length=255, blank=True, null=True)
    area_destino = models.CharField(max_length=255, blank=True, null=True)
    prioridad = models.CharField(max_length=10, blank=True, null=True)
    dias_estimados = models.IntegerField(blank=True, null=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='Pendiente')
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.id_tramite} - {self.tipo_tramite}"

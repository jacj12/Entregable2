from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Tramite
from .serializers import TramiteSerializer
from .ml_service import predecir_prioridad
import uuid

class TramiteViewSet(viewsets.ModelViewSet):
    queryset = Tramite.objects.all().order_by('-fecha_creacion')
    serializer_class = TramiteSerializer

    def create(self, request, *args, **kwargs):
        data = request.data.copy()
        
        if not data.get('id_tramite'):
            data['id_tramite'] = f"TM-{str(uuid.uuid4())[:8].upper()}"

        tipo_tramite = data.get('tipo_tramite', '')
        
        # Predecir prioridad usando el modelo de ML
        prioridad = predecir_prioridad(tipo_tramite)
        data['prioridad'] = prioridad

        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

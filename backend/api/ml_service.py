import os
import joblib
from django.conf import settings

MODEL_PATH = os.path.join(settings.BASE_DIR, 'ml_models', 'modelo_gestion_documental.pkl')

try:
    modelo = joblib.load(MODEL_PATH)
except Exception as e:
    print(f"Error cargando el modelo: {e}")
    modelo = None

def predecir_prioridad(tipo_tramite):
    if modelo is None:
        return "Sin Modelo"
    
    try:
        prediccion = modelo.predict([tipo_tramite])
        return str(prediccion[0])
    except Exception as e:
        print(f"Error al predecir: {e}")
        return "Error"

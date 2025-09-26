from django.urls import path
from .views import AvisosVigentesListView  # ← Aquí ocurre el error si la clase no existe
app_name = "avisos"

urlpatterns = [
    path("", AvisosVigentesListView.as_view(), name="vigentes"),
]

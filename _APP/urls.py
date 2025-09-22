from django.urls import path
from . import views
urlpatterns = [
    path('_APP/',views.site_app, name='_APP'),
    path('_index/',views.index, name='index'),
    path('termos/',views.chamar_site1, name='termos'),
    path('propriedade/',views.chamar_site2, name='propriedade')
]

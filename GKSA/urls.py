
from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('_APP1/',include('_APP.urls')),
    path('index/',include('_APP.urls')),
    path('termos/',include('_APP.urls')),
    path('propriedade/',include('_APP.urls'))
]

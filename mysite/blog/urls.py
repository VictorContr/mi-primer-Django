# blog/urls.py
from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    # URLs de los posts
    path('', views.post_list, name='lista_posts'),  
    path('<int:id>/', views.post_detail, name='detalle_post'), 
    
    # URLs de las páginas estáticas
    path('acerca/', views.about, name='acerca_de'), 
    path('contacto/', views.contact, name='contacto'), 
]
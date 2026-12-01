from django.urls import path
from . import views

urlpatterns = [
    ## Index
    path('', views.index, name='index'),
    path('contacto/', views.contacto, name='contacto'),
    path('faq/', views.faq, name='faq'),
    path('nuestra-mision/', views.mision, name='mision'),

    ## Autenticación
    path('login/', views.login_view, name='login_view'),

    ## Usuario
    path('usuario/', views.inicioU, name='inicioU'),
    path('usuario/salir/', views.usuario_logout, name='usuario_logout'),
    path('usuario/perfilU/', views.perfilU, name='perfilU'),
    path('usuario/graficos/', views.graficosU, name='graficosU'),
    path('usuario/perfil/editar/', views.editar_perfilU, name='editar_perfilU'),
    path('usuario/buscador/', views.buscadorU, name='buscadorU'),
    path('usuario/mensajes/', views.mensajesU, name='mensajesU'),
    path('usuario/notificaciones/', views.notificacionesU, name='notificacionesU'),
    path('usuario/mantenedor-limites/', views.mantenedor_disgustosU, name='mantenedor_disgustosU'),
    path('usuario/mantenedor-conexiones/', views.mantenedor_matchesU, name='mantenedor_matchesU'),
    path('usuario/targets/', views.targetsU, name='targetsU'),
    path('api/targets/', views.api_targets, name='api_targets'),
    
    ## Administrador
    path('administrador/', views.administrador, name='administrador'),
    path('administrador/inicio/', views.admin_inicio, name='admin_inicio'),
    path('administrador/estadisticas/', views.admin_estadisticas, name='admin_estadisticas'),
    path('administrador/notificaciones/', views.admin_notificaciones, name='admin_notificaciones'),
    path('administrador/usuarios/', views.admin_usuarios, name='admin_usuarios'),
    path("administrador/mensajes/", views.admin_mensajes, name="admin_mensajes"),
]

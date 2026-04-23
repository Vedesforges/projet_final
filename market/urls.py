from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home_view, name='home'),

    # Auth
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Products
    path('produits/', views.product_list_view, name='product_list'),
    path('produits/nouveau/', views.product_create_view, name='product_create'),
    path('produits/<int:pk>/', views.product_detail_view, name='product_detail'),
    path('produits/<int:pk>/modifier/', views.product_update_view, name='product_update'),
    path('produits/<int:pk>/supprimer/', views.product_delete_view, name='product_delete'),
    path('produits/<int:pk>/favori/', views.toggle_favorite_view, name='toggle_favorite'),

    # User
    path('mes-produits/', views.my_products_view, name='my_products'),
    path('profil/', views.profile_view, name='profile'),
    path('vendeur/<str:username>/', views.seller_profile_view, name='seller_profile'),
    path('messages/<int:pk>/lus/', views.mark_messages_read_view, name='mark_messages_read'),

]

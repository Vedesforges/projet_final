from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from market import views as market_views

urlpatterns = [
    # Custom admin dashboard routes must be declared before Django admin,
    # otherwise /admin/... is captured by admin.site.urls and returns 404.
    path('admin/tableau-bord/', market_views.admin_dashboard_view, name='admin_dashboard'),
    path('admin/produits/', market_views.admin_products_view, name='admin_products'),
    path('admin/produits/<int:pk>/dispo/', market_views.admin_toggle_product_availability, name='admin_toggle_product_availability'),
    path('admin/produits/<int:pk>/supprimer/', market_views.admin_delete_product, name='admin_delete_product'),
    path('admin/utilisateurs/', market_views.admin_users_view, name='admin_users'),
    path('admin/utilisateurs/<int:user_id>/admin/', market_views.admin_toggle_user_admin, name='admin_toggle_user_admin'),
    path('admin/categories/', market_views.admin_categories_view, name='admin_categories'),
    path('admin/messages/', market_views.admin_messages_view, name='admin_messages'),
    path('admin/', admin.site.urls),
    path('', include('market.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

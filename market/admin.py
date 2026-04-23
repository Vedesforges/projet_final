from django.contrib import admin
from .models import Product, Category, Favorite, Message, AdminProfile


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'icon']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['title', 'seller', 'price', 'category', 'condition', 'is_available', 'created_at']
    list_filter = ['category', 'condition', 'is_available', 'created_at']
    search_fields = ['title', 'description', 'seller__username']
    list_editable = ['is_available']
    date_hierarchy = 'created_at'


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ['user', 'product', 'created_at']


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['sender', 'recipient', 'product', 'created_at', 'is_read']
    list_filter = ['is_read', 'created_at']


@admin.register(AdminProfile)
class AdminProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'is_admin', 'created_at']
    list_filter = ['is_admin']
    search_fields = ['user__username', 'user__email']
    readonly_fields = ['created_at', 'updated_at']

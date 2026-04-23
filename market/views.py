from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Q, Count
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.contrib.auth.models import User

from .models import Product, Category, Favorite, Message, AdminProfile
from .forms import (
    RegisterForm, LoginForm, ProductForm,
    MessageForm, SearchForm, ProfileForm
)


# ─────────────────────────────────────────────
#  AUTH VIEWS
# ─────────────────────────────────────────────

def is_admin_user(user):
    """Vérifie si l'utilisateur est admin"""
    if hasattr(user, 'admin_profile'):
        return user.admin_profile.is_admin
    return user.is_superuser


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Créer un profil admin par défaut
            AdminProfile.objects.get_or_create(user=user, defaults={'is_admin': False})
            login(request, user)
            messages.success(request, f'Bienvenue sur The Market, {user.first_name} ! 🎉')
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'market/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            
            # Créer ou récupérer le profil admin
            admin_profile, created = AdminProfile.objects.get_or_create(user=user, defaults={'is_admin': False})
            
            # Si l'utilisateur est marqué comme admin, lui donner les droits
            if admin_profile.is_admin:
                user.is_staff = True
                user.is_superuser = True
                user.save()
            
            login(request, user)
            
            # Rediriger vers le tableau de bord admin s'il est admin
            if is_admin_user(user):
                messages.success(request, f'Bienvenue Admin, {user.first_name or user.username} ! 🔐')
                next_url = request.GET.get('next', 'admin_dashboard')
                return redirect(next_url)
            else:
                messages.success(request, f'Bienvenue, {user.first_name or user.username} !')
                next_url = request.GET.get('next', 'home')
                return redirect(next_url)
        else:
            messages.error(request, 'Identifiants incorrects. Veuillez réessayer.')
    else:
        form = LoginForm()
    return render(request, 'market/login.html', {'form': form})


@login_required
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.info(request, 'Vous avez été déconnecté.')
        return redirect('home')
    return redirect('home')


# ─────────────────────────────────────────────
#  CORE VIEWS
# ─────────────────────────────────────────────

def home_view(request):
    featured_products = Product.objects.filter(is_available=True).select_related('seller', 'category')[:8]
    categories = Category.objects.annotate(product_count=Count('products')).filter(product_count__gt=0)
    recent_products = Product.objects.filter(is_available=True).order_by('-created_at')[:4]
    stats = {
        'total_products': Product.objects.filter(is_available=True).count(),
        'total_sellers': User.objects.filter(products__isnull=False).distinct().count(),
        'total_categories': Category.objects.count(),
    }
    return render(request, 'market/home.html', {
        'featured_products': featured_products,
        'categories': categories,
        'recent_products': recent_products,
        'stats': stats,
    })


def product_list_view(request):
    form = SearchForm(request.GET)
    products = Product.objects.filter(is_available=True).select_related('seller', 'category')
    categories = Category.objects.annotate(product_count=Count('products'))
    favorite_product_ids = []

    query = request.GET.get('q', '')
    category_slug = request.GET.get('category', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')
    condition = request.GET.get('condition', '')
    sort = request.GET.get('sort', '-created_at')

    if query:
        products = products.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(seller__username__icontains=query)
        )
    if category_slug:
        products = products.filter(category__slug=category_slug)
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)
    if condition:
        products = products.filter(condition=condition)

    sort_options = {
        '-created_at': 'Plus récents',
        'created_at': 'Plus anciens',
        'price': 'Prix croissant',
        '-price': 'Prix décroissant',
    }
    if sort in sort_options:
        products = products.order_by(sort)

    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    if request.user.is_authenticated:
        favorite_product_ids = list(
            Favorite.objects.filter(user=request.user).values_list('product_id', flat=True)
        )

    return render(request, 'market/product_list.html', {
        'products': page_obj,
        'categories': categories,
        'form': form,
        'query': query,
        'selected_category': category_slug,
        'sort': sort,
        'sort_options': sort_options,
        'total_count': products.count(),
        'favorite_product_ids': favorite_product_ids,
    })


def product_detail_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.views_count += 1
    product.save(update_fields=['views_count'])

    is_favorite = False
    if request.user.is_authenticated:
        is_favorite = Favorite.objects.filter(user=request.user, product=product).exists()

    message_form = MessageForm()
    if request.method == 'POST' and request.user.is_authenticated:
        if request.user == product.seller:
            messages.error(request, 'Vous ne pouvez pas vous envoyer un message.')
        else:
            message_form = MessageForm(request.POST)
            if message_form.is_valid():
                msg = message_form.save(commit=False)
                msg.sender = request.user
                msg.recipient = product.seller
                msg.product = product
                msg.save()
                messages.success(request, 'Message envoyé au vendeur !')
                return redirect('product_detail', pk=pk)

    similar_products = Product.objects.filter(
        category=product.category, is_available=True
    ).exclude(pk=pk)[:4]

    return render(request, 'market/product_detail.html', {
        'product': product,
        'is_favorite': is_favorite,
        'message_form': message_form,
        'similar_products': similar_products,
    })


# ─────────────────────────────────────────────
#  CRUD VIEWS
# ─────────────────────────────────────────────

@login_required
def product_create_view(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.seller = request.user
            product.save()
            messages.success(request, f'"{product.title}" a été publié avec succès ! ✅')
            return redirect('product_detail', pk=product.pk)
    else:
        form = ProductForm()
    return render(request, 'market/product_form.html', {'form': form, 'action': 'Publier'})


@login_required
def product_update_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if product.seller != request.user:
        messages.error(request, 'Vous n\'êtes pas autorisé à modifier ce produit.')
        return redirect('product_detail', pk=pk)

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, f'"{product.title}" a été mis à jour ! ✅')
            return redirect('product_detail', pk=product.pk)
    else:
        form = ProductForm(instance=product)
    return render(request, 'market/product_form.html', {'form': form, 'product': product, 'action': 'Modifier'})


@login_required
def product_delete_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if product.seller != request.user:
        messages.error(request, 'Vous n\'êtes pas autorisé à supprimer ce produit.')
        return redirect('product_detail', pk=pk)

    if request.method == 'POST':
        title = product.title
        product.delete()
        messages.success(request, f'"{title}" a été supprimé.')
        return redirect('my_products')
    return render(request, 'market/product_confirm_delete.html', {'product': product})


# ─────────────────────────────────────────────
#  USER VIEWS
# ─────────────────────────────────────────────

@login_required
def my_products_view(request):
    products = Product.objects.filter(seller=request.user).order_by('-created_at')
    return render(request, 'market/my_products.html', {'products': products})


@login_required
def profile_view(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profil mis à jour !')
            return redirect('profile')
    else:
        form = ProfileForm(instance=request.user)
    
    user_products = Product.objects.filter(seller=request.user).order_by('-created_at')[:6]
    favorites = Favorite.objects.filter(user=request.user).select_related('product')[:6]
    received_messages = Message.objects.filter(recipient=request.user).select_related('sender', 'product').order_by('-created_at')[:10]
    unread_count = Message.objects.filter(recipient=request.user, is_read=False).count()
    
    return render(request, 'market/profile.html', {
        'form': form,
        'user_products': user_products,
        'favorites': favorites,
        'received_messages': received_messages,
        'unread_count': unread_count,
    })


def seller_profile_view(request, username):
    seller = get_object_or_404(User, username=username)
    products = Product.objects.filter(seller=seller, is_available=True).order_by('-created_at')
    return render(request, 'market/seller_profile.html', {
        'seller': seller,
        'products': products,
    })


@login_required
def toggle_favorite_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    fav, created = Favorite.objects.get_or_create(user=request.user, product=product)
    if not created:
        fav.delete()
        is_favorite = False
    else:
        is_favorite = True

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'is_favorite': is_favorite})
    return redirect('product_detail', pk=pk)


@login_required
def mark_messages_read_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    Message.objects.filter(recipient=request.user, product=product, is_read=False).update(is_read=True)
    return redirect('profile')


# ─────────────────────────────────────────────
#  ADMIN VIEWS
# ─────────────────────────────────────────────

@login_required
@user_passes_test(is_admin_user)
def admin_dashboard_view(request):
    """Tableau de bord d'administration"""
    stats = {
        'total_products': Product.objects.count(),
        'total_users': User.objects.count(),
        'total_categories': Category.objects.count(),
        'total_messages': Message.objects.count(),
        'total_admins': AdminProfile.objects.filter(is_admin=True).count(),
        'products_available': Product.objects.filter(is_available=True).count(),
        'products_unavailable': Product.objects.filter(is_available=False).count(),
    }
    
    recent_products = Product.objects.order_by('-created_at')[:5]
    recent_messages = Message.objects.order_by('-created_at')[:5]
    recent_users = User.objects.order_by('-date_joined')[:5]
    
    return render(request, 'market/admin_dashboard.html', {
        'stats': stats,
        'recent_products': recent_products,
        'recent_messages': recent_messages,
        'recent_users': recent_users,
    })


@login_required
@user_passes_test(is_admin_user)
def admin_products_view(request):
    """Gestion des produits pour les admins"""
    products = Product.objects.all().select_related('seller', 'category').order_by('-created_at')
    
    # Pagination
    paginator = Paginator(products, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'market/admin_products.html', {
        'products': page_obj,
    })


@login_required
@user_passes_test(is_admin_user)
def admin_users_view(request):
    """Gestion des utilisateurs pour les admins"""
    users = User.objects.all().order_by('-date_joined')
    
    # Pagination
    paginator = Paginator(users, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'market/admin_users.html', {
        'users': page_obj,
    })


@login_required
@user_passes_test(is_admin_user)
def admin_categories_view(request):
    """Gestion des catégories pour les admins"""
    categories = Category.objects.all().order_by('name')
    
    return render(request, 'market/admin_categories.html', {
        'categories': categories,
    })


@login_required
@user_passes_test(is_admin_user)
def admin_messages_view(request):
    """Gestion des messages pour les admins"""
    messages_list = Message.objects.all().select_related('sender', 'recipient', 'product').order_by('-created_at')
    
    # Pagination
    paginator = Paginator(messages_list, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'market/admin_messages.html', {
        'messages': page_obj,
    })


@login_required
@user_passes_test(is_admin_user)
def admin_toggle_product_availability(request, pk):
    """Basculer la disponibilité d'un produit"""
    product = get_object_or_404(Product, pk=pk)
    product.is_available = not product.is_available
    product.save()
    
    status = "disponible" if product.is_available else "indisponible"
    messages.success(request, f'Produit "{product.title}" marqué comme {status}.')
    return redirect('admin_products')


@login_required
@user_passes_test(is_admin_user)
def admin_delete_product(request, pk):
    """Supprimer un produit"""
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        title = product.title
        product.delete()
        messages.success(request, f'Produit "{title}" supprimé.')
        return redirect('admin_products')
    
    return render(request, 'market/admin_confirm_delete.html', {'product': product})


@login_required
@user_passes_test(is_admin_user)
def admin_toggle_user_admin(request, user_id):
    """Basculer le statut d'administrateur pour un utilisateur"""
    user = get_object_or_404(User, pk=user_id)
    admin_profile = AdminProfile.objects.get(user=user)
    admin_profile.is_admin = not admin_profile.is_admin
    admin_profile.save()
    
    status = "administrateur" if admin_profile.is_admin else "utilisateur"
    messages.success(request, f'{user.username} est maintenant {status}.')
    return redirect('admin_users')

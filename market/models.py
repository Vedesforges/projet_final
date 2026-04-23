from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Nom")
    slug = models.SlugField(unique=True)
    icon = models.CharField(max_length=50, default='bi-tag', verbose_name="Icône Bootstrap")

    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('product_list') + f'?category={self.slug}'


class Product(models.Model):
    CONDITION_CHOICES = [
        ('new', 'Neuf'),
        ('like_new', 'Comme neuf'),
        ('good', 'Bon état'),
        ('fair', 'État correct'),
        ('poor', 'Mauvais état'),
    ]

    title = models.CharField(max_length=200, verbose_name="Titre")
    description = models.TextField(verbose_name="Description")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Prix (HTG)")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='products', verbose_name="Catégorie")
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES, default='good', verbose_name="État")
    location = models.CharField(max_length=100, blank=True, verbose_name="Localisation")
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Image")
    seller = models.ForeignKey(User, on_delete=models.CASCADE, related_name='products', verbose_name="Vendeur")
    is_available = models.BooleanField(default=True, verbose_name="Disponible")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    views_count = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Produit"
        verbose_name_plural = "Produits"
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('product_detail', kwargs={'pk': self.pk})


class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='favorited_by')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'product')
        verbose_name = "Favori"
        verbose_name_plural = "Favoris"

    def __str__(self):
        return f"{self.user.username} → {self.product.title}"


class Message(models.Model):
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_messages')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='messages')
    content = models.TextField(verbose_name="Message")
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['created_at']
        verbose_name = "Message"
        verbose_name_plural = "Messages"

    def __str__(self):
        return f"{self.sender.username} → {self.recipient.username}: {self.product.title}"


class AdminProfile(models.Model):
    """Modèle pour identifier les utilisateurs avec droits d'administration"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='admin_profile')
    is_admin = models.BooleanField(default=False, verbose_name="Est administrateur")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Profil Admin"
        verbose_name_plural = "Profils Admin"

    def __str__(self):
        return f"Admin: {self.user.username}" if self.is_admin else f"Utilisateur: {self.user.username}"
    
    def save(self, *args, **kwargs):
        """Quand on marque quelqu'un comme admin, lui donner tous les droits"""
        if self.is_admin:
            self.user.is_staff = True
            self.user.is_superuser = True
            self.user.save()
        else:
            self.user.is_staff = False
            self.user.is_superuser = False
            self.user.save()
        super().save(*args, **kwargs)

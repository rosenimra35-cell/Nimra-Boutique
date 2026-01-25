from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView
from products.views import get_products
from orders.views import get_cart, add_to_cart, remove_from_cart

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='index.html')),
    path('cart.html', TemplateView.as_view(template_name='cart.html')),
    path('api/products/', get_products),
    path('api/cart/', get_cart),
    
    path('api/add-to-cart/', add_to_cart), # <--- Add this new line
    path('api/remove-from-cart/<int:item_id>/', remove_from_cart),
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

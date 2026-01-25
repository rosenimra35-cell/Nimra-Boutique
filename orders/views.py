from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Cart, CartItem
from products.models import Product
from .serializers import CartSerializer

@api_view(['GET'])
def get_cart(request):
    cart = Cart.objects.first()
    serializer = CartSerializer(cart)
    return Response(serializer.data)

@api_view(['POST'])
def add_to_cart(request):
    # 1. Get the data sent by the user (Product ID)
    product_id = request.data.get('product_id')
    
    # 2. Find the cart (Using the first one for now)
    cart = Cart.objects.first()
    
    # 3. Find the product
    product = Product.objects.get(id=product_id)
    
    # 4. Check if item is already in cart
    item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    
    if not created:
        item.quantity += 1 # If it exists, just add 1 more
        item.save()
        
    # 5. Return the updated cart
    serializer = CartSerializer(cart)
    return Response(serializer.data)

@api_view(['DELETE'])
def remove_from_cart(request, item_id):
    try:
        # Find the specific item inside the cart
        item = CartItem.objects.get(id=item_id)
        item.delete()
    except CartItem.DoesNotExist:
        pass # If it's already gone, do nothing
        
    # Return the updated cart so the page refreshes
    cart = Cart.objects.first()
    serializer = CartSerializer(cart)
    return Response(serializer.data)
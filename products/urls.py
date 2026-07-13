from django.urls import path
from products import views


urlpatterns = [
    path('products/', views.ProductListCreateView.as_view(), name='product-list-create'),
]
from django.urls import path,include
from books.views import BookViewSet,BorrowViewSet,CategoryViewSet
from rest_framework import routers

router = routers.DefaultRouter()
router.register('books',BookViewSet,basename='books')
router.register('borrow',BorrowViewSet,basename='borrow')
router.register('categories',CategoryViewSet,basename='categories')

urlpatterns = [
    path('',include(router.urls)),
]

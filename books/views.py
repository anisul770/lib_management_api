from django.shortcuts import render
from books.serializers import BookListSerializers,BookUpdateSerializers,BookAddSerializers,BorrowRecordSerializer,CategoryListSerializer
from books.models import Book,Category,BorrowRecord
from rest_framework.viewsets import ModelViewSet
from django.db.models import Count
# Create your views here.

class BookViewSet(ModelViewSet):
    http_method_names = ['get','post','patch','delete']
    def get_queryset(self):
        return Book.objects.select_related('author','category').all()
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return BookAddSerializers
        if self.request.method == 'PATCH':
            return BookUpdateSerializers
        return BookListSerializers
    
class BorrowViewSet(ModelViewSet):
    queryset = BorrowRecord.objects.all()
    serializer_class = BorrowRecordSerializer
    
class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.annotate(total_books = Count("book")).all()
    serializer_class = CategoryListSerializer

from rest_framework import serializers
from books.models import Category,Book,BorrowRecord
from users.models import Author

class SimpleAuthorSerializers(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ['id','name']
class SimpleCategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['name']

class BookListSerializers(serializers.ModelSerializer):
    author = SimpleAuthorSerializers()
    category = SimpleCategorySerializers()
    class Meta:
        model = Book
        fields = ['id','title','status','author','category','author','category']

class BookUpdateSerializers(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['status']

class BookAddSerializers(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id','title','status','author','category']


class BorrowRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = BorrowRecord
        fields = ['book','member','borrow_date','return_date','status']
        
class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['name','description','total_books']
    
    total_books = serializers.IntegerField(read_only = True,help_text = "Return the number of products in this category")
from rest_framework.serializers import ModelSerializer
from books.models import Category,Book,BorrowRecord
from users.models import Author

class SimpleAuthorSerializers(ModelSerializer):
    class Meta:
        model = Author
        fields = ['id','name']
class SimpleCategorySerializers(ModelSerializer):
    class Meta:
        model = Category
        fields = ['name']

class BookListSerializers(ModelSerializer):
    author = SimpleAuthorSerializers()
    category = SimpleCategorySerializers()
    class Meta:
        model = Book
        fields = ['id','title','status','author','category','author','category']

class BookUpdateSerializers(ModelSerializer):
    class Meta:
        model = Book
        fields = ['status']

class BookAddSerializers(ModelSerializer):
    class Meta:
        model = Book
        fields = ['id','title','status','author','category']
        
class BorrowRecordSerializer(ModelSerializer):
    class Meta:
        model = BorrowRecord
        fields = ['book','member','borrow_date','return_date','status']
        
class CategoryListSerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = ['name','description']
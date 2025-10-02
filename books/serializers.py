from rest_framework import serializers
from .models import Author, Book, Category

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = '__all__'

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class BookReadSerializer(serializers.ModelSerializer):
    # To get the author and categories indetail
    # author = AuthorSerializer()
    # categories = CategorySerializer(many=True)

    # return the string representation of the related fields which is __str__
    author = serializers.StringRelatedField()
    categories = serializers.StringRelatedField(many=True)

    class Meta:
        model = Book
        fields = '__all__'


class BookWriteSerializer(serializers.ModelSerializer):
    # use the ID of the author and categories for write operations
    class Meta:
        model = Book
        fields = '__all__'



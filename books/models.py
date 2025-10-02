from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=50, unique=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    author = models.ForeignKey(Author, on_delete = models.CASCADE,related_name='books')
    categories = models.ManyToManyField(Category)
    publish_date = models.DateField()
    available = models.BooleanField(default = True)
    image = models.ImageField(upload_to='book',blank=True, null=True)
    
    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['title', 'author'], name='unique_book_author')
        ]

    def __str__(self):
        return self.title
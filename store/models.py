from django.db import models
class Category(models.Model):

    name = models.CharField(max_length=100)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name
class Product(models.Model):

    name = models.CharField(max_length=200)

    price = models.IntegerField()

    image = models.ImageField(upload_to='products/')

    description = models.TextField()

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    rating = models.FloatField(default=4.5)

    def __str__(self):
        return self.name
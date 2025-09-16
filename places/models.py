from django.db import models
from django.contrib.auth.models import User


class Place(models.Model):
    TYPE_CHOICES = [
        ('restaurant', 'Ресторан'),
        ('park', 'Парк'),
        ('museum', 'Музей'),
        ('bar', 'Бар'),
        ('cafe', 'Кафе'),
        ('cinema', 'Кінотеатр'),
        ('other', 'Інше'),
    ]

    name = models.CharField(max_length=255, verbose_name='Назва місця')
    description = models.TextField(blank=True, null=True, verbose_name='Опис')
    location = models.CharField(max_length=255, blank=True, null=True, verbose_name='Локація')
    type = models.CharField(max_length=50, choices=TYPE_CHOICES, default='other', verbose_name='Тип місця')
    rating = models.IntegerField(verbose_name='Рейтинг')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата додавання')
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Користувач')

    image = models.ImageField(
        upload_to='places/images/',
        blank=True,
        null=True,
        verbose_name='Фото місця'
    )

    def __str__(self):
        return self.name

    def get_rating_stars(self):
        return '★' * self.rating + '☆' * (5 - self.rating)

    def get_short_description(self):
        if self.description:
            words = self.description.split()
            if len(words) > 10:
                return ' '.join(words[:10]) + '...'
            else:
                return self.description
        return ""
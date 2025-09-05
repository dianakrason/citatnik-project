from django.db import models

class Quote(models.Model):
    # виды источников
    MOVIE = 'movie'
    BOOK = 'book'
    GAME = 'game'
    SOURCE_TYPES = [
        (MOVIE, 'Фильм'),
        (BOOK, 'Книга'),
        (GAME, 'Видеоигра'),
    ]
    
    text = models.TextField(verbose_name="Текст цитаты")
    source_type = models.CharField(
        max_length=10, 
        choices=SOURCE_TYPES, 
        verbose_name="Тип источника"
    )
    source_name = models.CharField(max_length=200, verbose_name="Название источника")
    weight = models.PositiveIntegerField(
        default=1, 
        verbose_name="Вес",
        help_text="Чем выше вес, тем больше шанс показа цитаты"
    )
    likes = models.PositiveIntegerField(default=0, verbose_name="Лайки")
    dislikes = models.PositiveIntegerField(default=0, verbose_name="Дизлайки")
    views = models.PositiveIntegerField(default=0, verbose_name="Просмотры")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        verbose_name = "Цитата"
        verbose_name_plural = "Цитаты"

    def __str__(self):
        return f"{self.text[:50]}..."
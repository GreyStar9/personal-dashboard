from django.db import models
INTEREST_CHOICES = [('world','Мир'),('tech','Технологии'),('science','Наука'),('business','Бизнес'),('sports','Спорт'),('entertainment','Развлечения')]
class Profile(models.Model):
    birth_date = models.DateField(null=True, blank=True)
    interests = models.JSONField(default=list, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self): return f'Profile #{self.pk}'
class Habit(models.Model):
    title = models.CharField(max_length=120)
    icon = models.CharField(max_length=8, default='✨')
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title
class HabitLog(models.Model):
    habit = models.ForeignKey(Habit, on_delete=models.CASCADE, related_name='logs')
    date = models.DateField()
    class Meta: unique_together = ('habit', 'date')
    def __str__(self): return f'{self.habit} @ {self.date}'
class NewsReaction(models.Model):
    KIND_CHOICES = [('like','Интересно'),('dislike','Не интересно')]
    news_id = models.CharField(max_length=255, db_index=True)
    category = models.CharField(max_length=32)
    kind = models.CharField(max_length=8, choices=KIND_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f'{self.kind}: {self.news_id}'
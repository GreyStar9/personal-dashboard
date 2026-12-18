from django.contrib import admin
from .models import Profile, Habit, HabitLog, NewsReaction
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin): pass
@admin.register(Habit)
class HabitAdmin(admin.ModelAdmin): pass
@admin.register(HabitLog)
class HabitLogAdmin(admin.ModelAdmin): pass
@admin.register(NewsReaction)
class NewsReactionAdmin(admin.ModelAdmin): pass
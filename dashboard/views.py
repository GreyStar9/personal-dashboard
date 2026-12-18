import datetime as dt
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.utils import timezone
from .models import Profile, Habit, HabitLog, NewsReaction
from .forms import ProfileForm, HabitForm
from .services import zodiac_for, age_on, horoscope_for, draw_tarot, roll_dice, fetch_all_news, score_news, label_for

def _get_profile():
    profile, _ = Profile.objects.get_or_create(pk=1)
    return profile

def index(request):
    profile = _get_profile()
    today = dt.date.today()
    selected_str = request.GET.get('date')
    try: selected = dt.date.fromisoformat(selected_str) if selected_str else today
    except: selected = today
    
    start = selected - dt.timedelta(days=3)
    week_days = [{'date': start + dt.timedelta(days=i), 'iso': (start + dt.timedelta(days=i)).isoformat(), 'is_today': (start + dt.timedelta(days=i)) == today, 'is_selected': (start + dt.timedelta(days=i)) == selected} for i in range(7)]
    
    habits = list(Habit.objects.all().order_by('id'))
    logs = {log.habit_id: log.id for log in HabitLog.objects.filter(date=selected, habit__in=habits)}
    
    zodiac = age = horoscope = None
    if profile.birth_date:
        z = zodiac_for(profile.birth_date)
        zodiac, age = z, age_on(profile.birth_date, today)
        horoscope = horoscope_for(z['name'], selected)
    
    interests = profile.interests or []
    news_items, news_errors = fetch_all_news()
    reactions = NewsReaction.objects.all()
    ranked = score_news(news_items, interests, reactions)
    
    likes = {label_for(r.category): 1 for r in reactions if r.kind == 'like'}
    dislikes = {label_for(r.category): 1 for r in reactions if r.kind == 'dislike'}
    
    context = {
        'profile': profile, 'profile_form': ProfileForm(instance=profile), 'habit_form': HabitForm(),
        'today': today, 'selected': selected, 'week_days': week_days, 'habits': habits, 'logs': logs,
        'zodiac': zodiac, 'age': age, 'horoscope': horoscope, 'news': ranked[:24], 'news_errors': news_errors,
        'tarot': request.session.get('tarot'), 'dice_history': request.session.get('dice_history', []),
        'adaptation_info': {'interests': [label_for(c) for c in interests], 'likes': likes, 'dislikes': dislikes},
    }
    return render(request, 'dashboard/index.html', context)

@require_POST
def profile_save(request):
    form = ProfileForm(request.POST, instance=_get_profile())
    if form.is_valid(): form.save()
    return redirect('index')

@require_POST
def habit_create(request):
    if HabitForm(request.POST).is_valid(): HabitForm(request.POST).save()
    return redirect('index')

@require_POST
def habit_delete(request, pk):
    get_object_or_404(Habit, pk=pk).delete()
    return redirect('index')

@require_POST
def habit_toggle(request):
    habit = get_object_or_404(Habit, pk=request.POST.get('habit_id'))
    date_str = request.POST.get('date') or dt.date.today().isoformat()
    try: d = dt.date.fromisoformat(date_str)
    except: d = dt.date.today()
    log = HabitLog.objects.filter(habit=habit, date=d).first()
    if log: log.delete()
    else: HabitLog.objects.create(habit=habit, date=d)
    return redirect(f'/?date={d.isoformat()}')

@require_POST
def tarot_draw(request):
    request.session['tarot'] = draw_tarot()
    return redirect('index')

@require_POST
def dice_roll(request):
    history = request.session.get('dice_history', [])
    history = ([roll_dice()] + history)[:10]
    request.session['dice_history'] = history
    return redirect('index')

@require_POST
def news_react(request):
    news_id, category, kind = request.POST.get('news_id'), request.POST.get('category'), request.POST.get('kind')
    if news_id and kind in ('like', 'dislike'):
        NewsReaction.objects.update_or_create(news_id=news_id, defaults={'category': category or '', 'kind': kind})
    return redirect('index')

@require_POST
def news_refresh(request): return redirect('index')

@require_POST
def adaptation_reset(request):
    NewsReaction.objects.all().delete()
    return redirect('index')
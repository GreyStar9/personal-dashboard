import hashlib, random, datetime as dt
from django.conf import settings
from django.utils import timezone
ZODIAC = [('Овен',(3,21),(4,19),'Огонь','♈'),('Телец',(4,20),(5,20),'Земля','♉'),('Близнецы',(5,21),(6,20),'Воздух','♊'),('Рак',(6,21),(7,22),'Вода','♋'),('Лев',(7,23),(8,22),'Огонь','♌'),('Дева',(8,23),(9,22),'Земля','♍'),('Весы',(9,23),(10,22),'Воздух','♎'),('Скорпион',(10,23),(11,21),'Вода','♏'),('Стрелец',(11,22),(12,21),'Огонь','♐'),('Козерог',(12,22),(1,19),'Земля','♑'),('Водолей',(1,20),(2,18),'Воздух','♒'),('Рыбы',(2,19),(3,20),'Вода','♓')]
def zodiac_for(date):
    m, d = date.month, date.day
    for name, (m1, d1), (m2, d2), element, symbol in ZODIAC:
        if (m, d) >= (m1, d1) and (m, d) <= (m2, d2): return {'name': name, 'element': element, 'symbol': symbol}
    return {'name': '?', 'element': '?', 'symbol': '?'}
def age_on(birth, today=None):
    today = today or dt.date.today()
    return today.year - birth.year - ((today.month, today.day) < (birth.month, birth.day))
def horoscope_for(sign, day):
    seed = hash((sign, day.isoformat()))
    rng = random.Random(seed)
    base = f'Сегодня день благоприятен для знака {sign}.'
    return f'{base} {rng.choice(["Удачный момент для начала нового.", "Обратите внимание на детали.", "Хороший день для общения."])}'
TARO_DECK = [('Шут', 'Новое начало'), ('Маг', 'Воля и ресурсы'), ('Солнце', 'Радость и успех'), ('Луна', 'Иллюзии и страхи')]
def draw_tarot():
    card, meaning = random.choice(TARO_DECK)
    return {'name': card, 'meaning': meaning, 'reversed': random.random() < 0.3, 'drawn_at': timezone.now().isoformat()}
def roll_dice():
    return {'value': random.randint(1, 6), 'rolled_at': timezone.now().isoformat()}
import feedparser
def fetch_all_news():
    errors, all_items = [], []
    for category, sources in settings.NEWS_FEEDS.items():
        for name, url in sources:
            try:
                feed = feedparser.parse(url, request_headers={'User-Agent': 'Dashboard/1.0'})
                if feed.bozo and not feed.entries:
                    errors.append(f'Источник {name} недоступен.')
                    continue
                for e in feed.entries[:settings.NEWS_ITEMS_PER_FEED]:
                    link = e.get('link', '')
                    if not link: continue
                    all_items.append({'news_id': hashlib.sha1(link.encode()).hexdigest()[:16], 'title': e.get('title',''), 'link': link, 'source': name, 'category': category, 'summary': (e.get('summary') or '')[:200], 'published': e.get('published',''), 'reasons': []})
            except Exception as exc:
                errors.append(f'Ошибка {name}: {exc}')
    return all_items, errors
def score_news(items, interests, reactions):
    interest_set = set(interests or [])
    cat_likes = {r.category: 1 for r in reactions if r.kind == 'like'}
    cat_dislikes = {r.category: 1 for r in reactions if r.kind == 'dislike'}
    scored = []
    for it in items:
        score, reasons = 0, []
        if it['category'] in interest_set:
            score += 3
            reasons.append(f'вы интересуетесь: {it["category"]}')
        if cat_likes.get(it['category']):
            score += 2
            reasons.append('вы лайкали эту тему')
        if cat_dislikes.get(it['category']):
            score -= 2
            reasons.append('вы дизлайкали эту тему')
        it['reasons'] = reasons
        scored.append((score, it))
    scored.sort(key=lambda x: -x[0])
    return [x[1] for x in scored]
def label_for(code): return dict(INTEREST_CHOICES).get(code, code)
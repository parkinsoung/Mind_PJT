from django.shortcuts import render, get_object_or_404
from django.db.models import Q, Case, When, IntegerField
from .models import MeditationGuide, ExerciseLibrary, MeridianSystem, Acupoint

# 유튜브 동영상 링크
YOUTUBE_LINKS = {
    '역근경': 'https://www.youtube.com/results?search_query=역근경',
    '세수경': 'https://www.youtube.com/results?search_query=세수경',
    '팔단금': 'https://www.youtube.com/results?search_query=팔단금',
}


def index(request):
    """메인 페이지"""
    recent_meditations = MeditationGuide.objects.all()[:3]
    
    # 운동법을 각 종류별로 하나씩 가져오기 (역근경, 세수경, 팔단금 순서)
    reverse_muscle = ExerciseLibrary.objects.filter(exercise_type='reverse_muscle_classic').first()
    hand_washing = ExerciseLibrary.objects.filter(exercise_type='hand_washing_classic').first()
    baduanjin = ExerciseLibrary.objects.filter(exercise_type='baduanjin').first()
    
    recent_exercises = [ex for ex in [reverse_muscle, hand_washing, baduanjin] if ex is not None]
    
    meridian_systems = MeridianSystem.objects.all()
    
    context = {
        'recent_meditations': recent_meditations,
        'recent_exercises': recent_exercises,
        'meridian_systems': meridian_systems,
        'youtube_links': YOUTUBE_LINKS,
    }
    return render(request, 'meditation/index.html', context)


def meditation_list(request):
    """명상 가이드 목록"""
    difficulty_filter = request.GET.get('difficulty', '')
    search_query = request.GET.get('search', '')
    
    meditations = MeditationGuide.objects.all()
    
    if difficulty_filter:
        meditations = meditations.filter(difficulty=difficulty_filter)
    
    if search_query:
        meditations = meditations.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    context = {
        'meditations': meditations,
        'difficulty_filter': difficulty_filter,
        'search_query': search_query,
    }
    return render(request, 'meditation/meditation_list.html', context)


def meditation_detail(request, pk):
    """명상 가이드 상세"""
    meditation = get_object_or_404(MeditationGuide, pk=pk)
    context = {
        'meditation': meditation,
    }
    return render(request, 'meditation/meditation_detail.html', context)


def exercise_list(request):
    """운동법 목록"""
    exercise_type_filter = request.GET.get('type', '')
    search_query = request.GET.get('search', '')
    
    # 운동법을 역근경, 세수경, 팔단금 순서로 정렬
    exercises = ExerciseLibrary.objects.all().annotate(
        exercise_order=Case(
            When(exercise_type='reverse_muscle_classic', then=1),
            When(exercise_type='hand_washing_classic', then=2),
            When(exercise_type='baduanjin', then=3),
            default=4,
            output_field=IntegerField(),
        )
    ).order_by('exercise_order', 'name')
    
    if exercise_type_filter:
        exercises = exercises.filter(exercise_type=exercise_type_filter)
    
    if search_query:
        exercises = exercises.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    context = {
        'exercises': exercises,
        'exercise_type_filter': exercise_type_filter,
        'search_query': search_query,
        'youtube_links': YOUTUBE_LINKS,
    }
    return render(request, 'meditation/exercise_list.html', context)


def exercise_detail(request, pk):
    """운동법 상세"""
    exercise = get_object_or_404(ExerciseLibrary, pk=pk)
    
    # 운동법 종류에 따른 유튜브 링크 매핑
    exercise_type_map = {
        'reverse_muscle_classic': '역근경',
        'hand_washing_classic': '세수경',
        'baduanjin': '팔단금',
    }
    
    youtube_link = None
    exercise_type_kr = exercise_type_map.get(exercise.exercise_type)
    if exercise_type_kr:
        youtube_link = YOUTUBE_LINKS.get(exercise_type_kr)
    
    context = {
        'exercise': exercise,
        'youtube_link': youtube_link,
    }
    return render(request, 'meditation/exercise_detail.html', context)


def meridian_list(request):
    """주천 시스템 목록"""
    cycle_type_filter = request.GET.get('type', '')
    
    meridians = MeridianSystem.objects.all()
    
    if cycle_type_filter:
        meridians = meridians.filter(cycle_type=cycle_type_filter)
    
    context = {
        'meridians': meridians,
        'cycle_type_filter': cycle_type_filter,
    }
    return render(request, 'meditation/meridian_list.html', context)


def meridian_detail(request, pk):
    """주천 시스템 상세"""
    meridian = get_object_or_404(MeridianSystem, pk=pk)
    acupoints = meridian.acupoints.all().order_by('order_in_meridian')
    
    context = {
        'meridian': meridian,
        'acupoints': acupoints,
    }
    return render(request, 'meditation/meridian_detail.html', context)


def acupoint_detail(request, pk):
    """혈도 상세"""
    acupoint = get_object_or_404(Acupoint, pk=pk)
    context = {
        'acupoint': acupoint,
    }
    return render(request, 'meditation/acupoint_detail.html', context)


def search(request):
    """통합 검색"""
    query = request.GET.get('q', '')
    results = {
        'meditations': [],
        'exercises': [],
        'meridians': [],
        'acupoints': [],
    }
    
    if query:
        results['meditations'] = MeditationGuide.objects.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        )[:10]
        
        results['exercises'] = ExerciseLibrary.objects.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )[:10]
        
        results['meridians'] = MeridianSystem.objects.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )[:10]
        
        results['acupoints'] = Acupoint.objects.filter(
            Q(name__icontains=query) | Q(location__icontains=query) | Q(effects__icontains=query)
        )[:10]
    
    context = {
        'query': query,
        'results': results,
    }
    return render(request, 'meditation/search.html', context)
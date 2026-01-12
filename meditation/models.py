from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class MeditationGuide(models.Model):
    """명상 및 단전 호흡 안내"""
    DIFFICULTY_CHOICES = [
        ('beginner', '초급'),
        ('intermediate', '중급'),
        ('advanced', '고급'),
    ]
    
    title = models.CharField(max_length=200, verbose_name='제목')
    description = models.TextField(verbose_name='설명')
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES, default='beginner', verbose_name='난이도')
    duration_minutes = models.PositiveIntegerField(verbose_name='소요 시간(분)', validators=[MinValueValidator(1)])
    steps = models.JSONField(verbose_name='단계별 안내', help_text='단계별 안내 내용을 리스트로 입력')
    breathing_method = models.TextField(verbose_name='호흡 방법', help_text='단전 호흡 방법 상세 설명')
    tips = models.TextField(blank=True, verbose_name='팁 및 주의사항')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='생성일')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='수정일')
    
    class Meta:
        verbose_name = '명상 가이드'
        verbose_name_plural = '명상 가이드'
        ordering = ['difficulty', 'duration_minutes']
    
    def __str__(self):
        return self.title


class ExerciseLibrary(models.Model):
    """역근경, 세수경, 팔단금 운동법"""
    EXERCISE_TYPE_CHOICES = [
        ('reverse_muscle_classic', '역근경'),
        ('hand_washing_classic', '세수경'),
        ('baduanjin', '팔단금'),
    ]
    
    name = models.CharField(max_length=200, verbose_name='운동법 이름')
    exercise_type = models.CharField(max_length=50, choices=EXERCISE_TYPE_CHOICES, verbose_name='운동 종류')
    description = models.TextField(verbose_name='설명')
    origin = models.TextField(blank=True, verbose_name='유래')
    benefits = models.TextField(verbose_name='효과')
    steps = models.JSONField(verbose_name='단계별 설명', help_text='단계별 설명을 리스트로 입력')
    image_url = models.URLField(blank=True, verbose_name='이미지 URL')
    video_url = models.URLField(blank=True, verbose_name='동영상 URL')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='생성일')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='수정일')
    
    class Meta:
        verbose_name = '운동법 라이브러리'
        verbose_name_plural = '운동법 라이브러리'
        ordering = ['exercise_type', 'name']
    
    def __str__(self):
        return f"{self.get_exercise_type_display()} - {self.name}"


class Acupoint(models.Model):
    """혈도 정보"""
    name = models.CharField(max_length=100, verbose_name='혈도 이름')
    name_pinyin = models.CharField(max_length=100, blank=True, verbose_name='병음')
    location = models.TextField(verbose_name='위치 설명')
    effects = models.TextField(verbose_name='효과')
    meridian = models.ForeignKey('MeridianSystem', on_delete=models.CASCADE, related_name='acupoints', verbose_name='소속 경락')
    order_in_meridian = models.PositiveIntegerField(verbose_name='경락 내 순서', help_text='해당 경락에서의 순서')
    location_image = models.ImageField(upload_to='acupoints/', blank=True, null=True, verbose_name='위치 이미지', help_text='혈도 위치를 표시한 그림 파일')
    location_image_url = models.URLField(blank=True, verbose_name='위치 이미지 URL', help_text='외부 이미지 URL (로컬 파일이 없을 경우)')
    
    class Meta:
        verbose_name = '혈도'
        verbose_name_plural = '혈도'
        ordering = ['meridian', 'order_in_meridian']
        unique_together = [['meridian', 'order_in_meridian']]
    
    def __str__(self):
        return f"{self.meridian.name} - {self.name}"


class MeridianSystem(models.Model):
    """소주천 및 대주천 운행 시스템"""
    CYCLE_TYPE_CHOICES = [
        ('small_heavenly_circle', '소주천'),
        ('large_heavenly_circle', '대주천'),
        ('twelve_meridians', '12경락'),
    ]
    
    name = models.CharField(max_length=100, verbose_name='주천 이름')
    cycle_type = models.CharField(max_length=50, choices=CYCLE_TYPE_CHOICES, verbose_name='주천 종류')
    description = models.TextField(verbose_name='설명')
    circulation_method = models.TextField(verbose_name='운기 방법', help_text='단계별 운기 방법 설명')
    circulation_order = models.JSONField(verbose_name='운행 순서', help_text='혈도 이름의 리스트로 운행 순서 입력')
    benefits = models.TextField(verbose_name='효과')
    precautions = models.TextField(blank=True, verbose_name='주의사항')
    meridian_diagram = models.ImageField(upload_to='meridians/', blank=True, null=True, verbose_name='경락도', help_text='경락 운행 경로를 표시한 그림 파일')
    meridian_diagram_url = models.URLField(blank=True, verbose_name='경락도 URL', help_text='외부 이미지 URL (로컬 파일이 없을 경우)')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='생성일')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='수정일')
    
    class Meta:
        verbose_name = '주천 시스템'
        verbose_name_plural = '주천 시스템'
        ordering = ['cycle_type', 'name']
    
    def __str__(self):
        return f"{self.get_cycle_type_display()} - {self.name}"
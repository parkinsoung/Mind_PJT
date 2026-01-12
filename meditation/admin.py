from django.contrib import admin
from .models import MeditationGuide, ExerciseLibrary, MeridianSystem, Acupoint


@admin.register(MeditationGuide)
class MeditationGuideAdmin(admin.ModelAdmin):
    list_display = ('title', 'difficulty', 'duration_minutes', 'created_at', 'updated_at')
    list_filter = ('difficulty', 'created_at')
    search_fields = ('title', 'description')
    ordering = ('difficulty', 'duration_minutes')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('기본 정보', {
            'fields': ('title', 'description', 'difficulty', 'duration_minutes')
        }),
        ('내용', {
            'fields': ('steps', 'breathing_method', 'tips')
        }),
        ('시스템 정보', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(ExerciseLibrary)
class ExerciseLibraryAdmin(admin.ModelAdmin):
    list_display = ('name', 'exercise_type', 'created_at', 'updated_at')
    list_filter = ('exercise_type', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('exercise_type', 'name')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('기본 정보', {
            'fields': ('name', 'exercise_type', 'description')
        }),
        ('상세 정보', {
            'fields': ('origin', 'benefits', 'steps', 'image_url', 'video_url')
        }),
        ('시스템 정보', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


class AcupointInline(admin.TabularInline):
    model = Acupoint
    extra = 1
    fields = ('name', 'name_pinyin', 'location', 'effects', 'order_in_meridian', 'location_image', 'location_image_url')
    ordering = ('order_in_meridian',)


@admin.register(MeridianSystem)
class MeridianSystemAdmin(admin.ModelAdmin):
    list_display = ('name', 'cycle_type', 'created_at', 'updated_at')
    list_filter = ('cycle_type', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('cycle_type', 'name')
    readonly_fields = ('created_at', 'updated_at')
    inlines = [AcupointInline]
    
    fieldsets = (
        ('기본 정보', {
            'fields': ('name', 'cycle_type', 'description')
        }),
        ('운기 정보', {
            'fields': ('circulation_method', 'circulation_order', 'benefits', 'precautions')
        }),
        ('이미지', {
            'fields': ('meridian_diagram', 'meridian_diagram_url')
        }),
        ('시스템 정보', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Acupoint)
class AcupointAdmin(admin.ModelAdmin):
    list_display = ('name', 'name_pinyin', 'meridian', 'order_in_meridian')
    list_filter = ('meridian', 'meridian__cycle_type')
    search_fields = ('name', 'name_pinyin', 'location', 'effects')
    ordering = ('meridian', 'order_in_meridian')
    
    fieldsets = (
        ('기본 정보', {
            'fields': ('name', 'name_pinyin', 'meridian', 'order_in_meridian')
        }),
        ('상세 정보', {
            'fields': ('location', 'effects')
        }),
        ('이미지', {
            'fields': ('location_image', 'location_image_url')
        }),
    )
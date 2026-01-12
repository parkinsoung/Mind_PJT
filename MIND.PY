#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
명상과 운기 안내 프로그램 (MIND)
Django 기반 명상, 단전 호흡, 역근경, 세수경, 소주천, 대주천 안내 시스템

사용법:
    python manage.py runserver
    
또는
    
    python MIND.PY
"""

import os
import sys
import django

# 유튜브 동영상 링크
YOUTUBE_LINKS = {
    '역근경': 'https://www.youtube.com/results?search_query=역근경',
    '세수경': 'https://www.youtube.com/results?search_query=세수경',
    '팔단금': 'https://www.youtube.com/results?search_query=팔단금',
}

def main():
    """프로그램 실행"""
    print("=" * 60)
    print("명상과 운기 안내 프로그램 (MIND)")
    print("=" * 60)
    print("\n이 프로그램은 다음 기능을 제공합니다:")
    print("  - 명상 및 단전 호흡 안내")
    print("  - 소림사 역근경 및 세수경 운동법")
    print("  - 소주천 및 대주천 운기법")
    print("  - 혈도 운행 순서 및 정보")
    print("  - 웹 기반 실시간 자료 조회")
    print("\n유튜브 동영상 링크:")
    print(f"  - 역근경: {YOUTUBE_LINKS['역근경']}")
    print(f"  - 세수경: {YOUTUBE_LINKS['세수경']}")
    print(f"  - 팔단금: {YOUTUBE_LINKS['팔단금']}")
    print("\n" + "=" * 60)
    print("프로그램을 시작합니다...")
    print("=" * 60 + "\n")
    
    # Django 설정
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mind_project.settings')
    django.setup()
    
    # 서버 실행 안내
    print("서버를 시작하려면 다음 명령을 실행하세요:")
    print("  python manage.py runserver")
    print("\n또는 관리자 페이지에 접근하려면:")
    print("  python manage.py createsuperuser")
    print("  python manage.py runserver")
    print("\n웹 브라우저에서 http://127.0.0.1:8000 으로 접속하세요.")
    print("=" * 60)

if __name__ == '__main__':
    main()
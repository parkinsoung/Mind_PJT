"""
초기 데이터를 JSON 파일에서 읽어 데이터베이스에 로드하는 스크립트
"""
import os
import sys
import django
import json
import io

# Windows 콘솔 인코딩 설정
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# Django 설정 로드
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mind_project.settings')
django.setup()

from meditation.models import MeditationGuide, ExerciseLibrary, MeridianSystem, Acupoint


def load_meditation_data():
    """명상 데이터 로드"""
    file_path = os.path.join('data', 'meditation_data.json')
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    for item in data:
        MeditationGuide.objects.update_or_create(
            title=item['title'],
            defaults={
                'description': item['description'],
                'difficulty': item['difficulty'],
                'duration_minutes': item['duration_minutes'],
                'steps': item['steps'],
                'breathing_method': item['breathing_method'],
                'tips': item.get('tips', ''),
            }
        )
    print(f"✓ {len(data)}개의 명상 가이드 데이터를 로드했습니다.")


def load_exercise_data():
    """운동법 데이터 로드"""
    file_path = os.path.join('data', 'exercise_data.json')
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    for item in data:
        ExerciseLibrary.objects.update_or_create(
            name=item['name'],
            defaults={
                'exercise_type': item['exercise_type'],
                'description': item['description'],
                'origin': item.get('origin', ''),
                'benefits': item['benefits'],
                'steps': item['steps'],
                'image_url': item.get('image_url', ''),
                'video_url': item.get('video_url', ''),
            }
        )
    print(f"✓ {len(data)}개의 운동법 데이터를 로드했습니다.")


def load_meridian_data():
    """주천 시스템 데이터 로드"""
    file_path = os.path.join('data', 'meridian_data.json')
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    meridian_objects = {}
    for item in data:
        meridian, created = MeridianSystem.objects.update_or_create(
            name=item['name'],
            defaults={
                'cycle_type': item['cycle_type'],
                'description': item['description'],
                'circulation_method': item['circulation_method'],
                'circulation_order': item['circulation_order'],
                'benefits': item['benefits'],
                'precautions': item.get('precautions', ''),
            }
        )
        meridian_objects[item['name']] = meridian
    print(f"✓ {len(data)}개의 주천 시스템 데이터를 로드했습니다.")
    return meridian_objects


def load_acupoint_data(meridian_objects):
    """혈도 데이터 로드"""
    file_path = os.path.join('data', 'acupoint_data.json')
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    total_acupoints = 0
    for meridian_group in data:
        meridian_name = meridian_group['meridian_name']
        meridian = meridian_objects.get(meridian_name)
        
        if not meridian:
            print(f"⚠ 경고: '{meridian_name}' 주천을 찾을 수 없습니다.")
            continue
        
        # 기존 혈도 삭제 (새로 로드하기 위해)
        Acupoint.objects.filter(meridian=meridian).delete()
        
        for acupoint_data in meridian_group['acupoints']:
            Acupoint.objects.create(
                name=acupoint_data['name'],
                name_pinyin=acupoint_data.get('name_pinyin', ''),
                location=acupoint_data['location'],
                effects=acupoint_data['effects'],
                meridian=meridian,
                order_in_meridian=acupoint_data['order_in_meridian']
            )
            total_acupoints += 1
    
    print(f"✓ {total_acupoints}개의 혈도 데이터를 로드했습니다.")


def main():
    print("=" * 50)
    print("초기 데이터 로드를 시작합니다...")
    print("=" * 50)
    
    try:
        load_meditation_data()
        load_exercise_data()
        meridian_objects = load_meridian_data()
        load_acupoint_data(meridian_objects)
        
        print("=" * 50)
        print("✓ 모든 데이터 로드가 완료되었습니다!")
        print("=" * 50)
    except Exception as e:
        print(f"✗ 오류 발생: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
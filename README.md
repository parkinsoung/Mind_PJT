# 명상과 운기 안내 프로그램 (MIND)

Django 기반 명상, 단전 호흡, 역근경, 세수경, 소주천, 대주천 안내 시스템입니다.

## 기능

- **명상 및 단전 호흡 안내**: 단계별 명상 가이드와 호흡법 제공
- **역근경 및 세수경**: 소림사 전통 운동법 상세 설명
- **소주천 및 대주천 운기법**: 기 순환 방법과 혈도 정보
- **혈도 운행 순서**: 체계적인 경락 시스템 안내
- **웹 기반 실시간 조회**: 반응형 웹 인터페이스로 모든 자료 조회 가능
- **검색 기능**: 통합 검색으로 원하는 정보 빠르게 찾기

## 설치 및 실행

### 1. 의존성 설치

```bash
pip install -r requirements.txt
```

### 2. 데이터베이스 마이그레이션

```bash
python manage.py migrate
```

### 3. 초기 데이터 로드

```bash
python load_initial_data.py
```

### 4. 관리자 계정 생성 (선택사항)

```bash
python manage.py createsuperuser
```

### 5. 서버 실행

```bash
python manage.py runserver
```

또는

```bash
python MIND.PY
```

### 6. 웹 브라우저 접속

- 메인 페이지: http://127.0.0.1:8000
- 관리자 페이지: http://127.0.0.1:8000/admin

## 프로젝트 구조

```
Mind_PJT/
├── mind_project/          # Django 프로젝트 설정
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── meditation/            # 메인 앱
│   ├── models.py          # 데이터 모델
│   ├── views.py           # 뷰 로직
│   ├── urls.py            # URL 라우팅
│   ├── admin.py           # 관리자 페이지
│   └── templates/         # HTML 템플릿
├── data/                  # 초기 데이터 (JSON)
│   ├── meditation_data.json
│   ├── exercise_data.json
│   ├── meridian_data.json
│   └── acupoint_data.json
├── static/                # 정적 파일
│   ├── css/
│   └── js/
├── load_initial_data.py   # 데이터 로드 스크립트
├── MIND.PY                # 프로그램 실행 파일
└── requirements.txt       # Python 패키지 목록
```

## 데이터 모델

1. **MeditationGuide**: 명상 및 단전 호흡 가이드
2. **ExerciseLibrary**: 역근경 및 세수경 운동법
3. **MeridianSystem**: 소주천 및 대주천 운기 시스템
4. **Acupoint**: 혈도 정보

## 사용 방법

1. 웹 브라우저에서 메인 페이지에 접속
2. 원하는 카테고리 선택 (명상 가이드, 운동법, 주천 시스템)
3. 검색 기능으로 특정 내용 검색
4. 각 항목 클릭하여 상세 정보 확인
5. 관리자 페이지에서 데이터 추가/수정/삭제 가능

## 이미지 추가 방법

### 경락도 이미지 추가
1. 관리자 페이지(http://127.0.0.1:8000/admin)에 로그인
2. "주천 시스템" 섹션에서 원하는 경락 선택
3. "경락도" 필드에 이미지 파일 업로드 또는 "경락도 URL"에 이미지 주소 입력
4. 이미지는 `media/meridians/` 디렉토리에 저장됩니다

### 혈도 위치 이미지 추가
1. 관리자 페이지에서 "혈도" 섹션 선택
2. 원하는 혈도 선택 또는 새로 생성
3. "위치 이미지" 필드에 이미지 파일 업로드 또는 "위치 이미지 URL"에 이미지 주소 입력
4. 이미지는 `media/acupoints/` 디렉토리에 저장됩니다

### 지원 이미지 형식
- JPG, JPEG
- PNG
- GIF
- WebP

**참고**: 로컬 파일과 URL 중 하나만 입력해도 됩니다. 둘 다 입력된 경우 로컬 파일이 우선 표시됩니다.

## 기술 스택

- **Backend**: Django 6.0
- **Database**: SQLite
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Icons**: Bootstrap Icons

## 라이센스

이 프로젝트는 교육 및 개인 사용 목적으로 제작되었습니다.
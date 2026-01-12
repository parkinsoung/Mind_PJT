// 명상과 운기 안내 프로그램 JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // 검색 폼 개선
    const searchForms = document.querySelectorAll('form[action*="search"]');
    searchForms.forEach(form => {
        const input = form.querySelector('input[type="search"], input[name="q"]');
        if (input && !input.value) {
            input.addEventListener('focus', function() {
                this.select();
            });
        }
    });

    // 카드 호버 효과 강화
    const cards = document.querySelectorAll('.card');
    cards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transition = 'all 0.3s ease';
        });
    });

    // 부드러운 스크롤
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // 활성 필터 표시
    const activeFilters = document.querySelectorAll('.btn-group .btn.active');
    activeFilters.forEach(btn => {
        btn.style.fontWeight = 'bold';
    });

    console.log('명상과 운기 안내 프로그램이 로드되었습니다.');
});
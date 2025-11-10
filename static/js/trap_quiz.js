document.addEventListener('DOMContentLoaded', () => {
    let currentQuestion = 1;
    const totalQuestions = 5;
    const form = document.getElementById('trapQuizForm');
    const nextBtn = document.getElementById('nextBtn');
    const submitBtn = document.getElementById('submitBtn');
    const progressBar = document.getElementById('progressBar');
    const currentQuestionNumSpan = document.getElementById('currentQuestionNum');
    const slides = document.querySelectorAll('.question-slide');

    // Initialize First Slide
    showSlide(1);

    // Event Listeners for Options
    document.querySelectorAll('.option').forEach(option => {
        option.addEventListener('click', function() {
            const siblings = this.closest('.options-group').querySelectorAll('.option');
            siblings.forEach(sib => sib.classList.remove('selected'));
            this.classList.add('selected');
            this.querySelector('input[type="radio"]').checked = true;
            nextBtn.disabled = false;
        });
    });

    // Next Button Click
    nextBtn.addEventListener('click', () => {
        if (currentQuestion < totalQuestions) {
            currentQuestion++;
            updateProgress();
            showSlide(currentQuestion);
            nextBtn.disabled = true;

            if (currentQuestion === totalQuestions) {
                nextBtn.style.display = 'none';
                submitBtn.style.display = 'inline-flex';
            }
        }
    });

    // Helper Functions
    function showSlide(questionNum) {
        slides.forEach(slide => {
            slide.classList.remove('active');
            gsap.set(slide, { opacity: 0, y: 30, display: 'none' });
        });
        const currentSlide = document.querySelector(`.question-slide[data-question="${questionNum}"]`);
        if (currentSlide) {
            currentSlide.classList.add('active');
            gsap.to(currentSlide, { display: 'block', opacity: 1, y: 0, duration: 0.5, ease: 'power2.out' });
        }
        currentQuestionNumSpan.textContent = questionNum;
    }

    function updateProgress() {
        progressBar.style.width = `${(currentQuestion / totalQuestions) * 100}%`;
    }
});
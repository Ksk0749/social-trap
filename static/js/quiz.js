document.addEventListener('DOMContentLoaded', () => {
    let currentQuestion = 1;
    const totalQuestions = 5;
    const form = document.getElementById('quizForm');
    const nextBtn = document.getElementById('nextBtn');
    const submitBtn = document.getElementById('submitBtn');
    const progressBar = document.getElementById('progressBar');
    const currentQuestionNumSpan = document.getElementById('currentQuestionNum');
    const slides = document.querySelectorAll('.question-slide');

    // --- Initialize First Slide ---
    showSlide(1);

    // --- Event Listeners for Options ---
    // Add click handlers to ALL options to enable the "Next" button
    document.querySelectorAll('.option').forEach(option => {
        option.addEventListener('click', function() {
            // 1. Remove 'selected' class from all siblings in this group
            const siblings = this.closest('.options-group').querySelectorAll('.option');
            siblings.forEach(sib => sib.classList.remove('selected'));
            
            // 2. Add 'selected' class to this clicked option
            this.classList.add('selected');
            
            // 3. Check the hidden radio button inside
            const radio = this.querySelector('input[type="radio"]');
            radio.checked = true;

            // 4. Enable the "Next" or "Submit" button
            nextBtn.disabled = false;
        });
    });

    // --- Next Button Click ---
    nextBtn.addEventListener('click', () => {
        if (currentQuestion < totalQuestions) {
            currentQuestion++;
            updateProgress();
            showSlide(currentQuestion);
            
            // Disable next button again for the new question
            nextBtn.disabled = true;

            // If it's the last question, swap "Next" for "Submit"
            if (currentQuestion === totalQuestions) {
                nextBtn.style.display = 'none';
                submitBtn.style.display = 'inline-flex';
            }
        }
    });

    // --- Helper Functions ---

    function showSlide(questionNum) {
        // Hide all slides first
        slides.forEach(slide => {
            slide.classList.remove('active');
            // Optional: Use GSAP to hide immediately
             gsap.set(slide, { opacity: 0, y: 30, display: 'none' });
        });

        // Find the new current slide
        const currentSlide = document.querySelector(`.question-slide[data-question="${questionNum}"]`);
        
        // Show it and animate it in with GSAP
        if (currentSlide) {
            currentSlide.classList.add('active');
             gsap.to(currentSlide, { 
                display: 'block', 
                opacity: 1, 
                y: 0, 
                duration: 0.5, 
                ease: 'power2.out' 
            });
        }
        
        // Update the counter text
        currentQuestionNumSpan.textContent = questionNum;
    }

    function updateProgress() {
        const progressPercentage = (currentQuestion / totalQuestions) * 100;
        progressBar.style.width = `${progressPercentage}%`;
    }
});
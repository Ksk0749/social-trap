document.addEventListener('DOMContentLoaded', () => {
    // --- Mobile Navigation Toggle ---
    const hamburger = document.querySelector('.hamburger');
    const navLinks = document.querySelector('.nav-links');

    hamburger.addEventListener('click', () => {
        navLinks.classList.toggle('active');
        hamburger.classList.toggle('active');
    });

    // --- GSAP Animation for CTA Button ---
    // This is optional and requires the GSAP CDN in your HTML
    if (typeof gsap !== 'undefined') {
        const ctaButton = document.querySelector('.cta-button');
        const arrowIcon = document.querySelector('.arrow-icon');

        ctaButton.addEventListener('mouseenter', () => {
            gsap.to(ctaButton, {
                scale: 1.05,
                boxShadow: '0 8px 20px rgba(231, 76, 60, 0.6)',
                duration: 0.2,
                ease: 'power1.out'
            });
            gsap.to(arrowIcon, { x: 5, duration: 0.2, ease: 'power1.out' });
        });

        ctaButton.addEventListener('mouseleave', () => {
            gsap.to(ctaButton, {
                scale: 1,
                boxShadow: '0 5px 15px rgba(231, 76, 60, 0.4)',
                duration: 0.2,
                ease: 'power1.out'
            });
            gsap.to(arrowIcon, { x: 0, duration: 0.2, ease: 'power1.out' });
        });
    }
});
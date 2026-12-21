// Theme toggle with localStorage support
const themeToggle = document.getElementById('themeToggle');
const rootElement = document.documentElement;

function applyTheme(theme) {
  rootElement.setAttribute('data-theme', theme);
  localStorage.setItem('portfolioTheme', theme);

  const icon = theme === 'dark' ? 'bi bi-sun-fill' : 'bi bi-moon-fill';
  themeToggle.innerHTML = `<i class="${icon}"></i>`;
}

function initializeTheme() {
  const savedTheme = localStorage.getItem('portfolioTheme');
  const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
  applyTheme(savedTheme || (prefersDark ? 'dark' : 'light'));
}

themeToggle.addEventListener('click', () => {
  const currentTheme = rootElement.getAttribute('data-theme');
  applyTheme(currentTheme === 'dark' ? 'light' : 'dark');
});

window.addEventListener('DOMContentLoaded', () => {
  initializeTheme();

  // Smooth scroll highlight state for navigation
  const sections = document.querySelectorAll('section[id]');
  const navLinks = document.querySelectorAll('.nav-link');

  const observerOptions = {
    root: null,
    rootMargin: '0px',
    threshold: 0.5,
  };

  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      const navLink = document.querySelector(`.nav-link[href="#${entry.target.id}"]`);
      if (entry.isIntersecting && navLink) {
        navLinks.forEach((link) => link.classList.remove('active'));
        navLink.classList.add('active');
      }
    });
  }, observerOptions);

  sections.forEach((section) => observer.observe(section));
});

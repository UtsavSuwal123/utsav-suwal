const themeToggle = document.getElementById('themeToggle');
const rootElement = document.documentElement;

// Initialize theme based on localStorage or system preference.
const savedTheme = localStorage.getItem('portfolioTheme');
if (savedTheme) {
    rootElement.setAttribute('data-theme', savedTheme);
    updateThemeIcon(savedTheme);
} else if (window.matchMedia('(prefers-color-scheme: dark)').matches) {
    rootElement.setAttribute('data-theme', 'dark');
    updateThemeIcon('dark');
}

function updateThemeIcon(theme) {
    const icon = themeToggle.querySelector('i');
    if (theme === 'dark') {
        icon.className = 'bi bi-sun-fill';
    } else {
        icon.className = 'bi bi-moon-fill';
    }
}

// Toggle between dark and light modes.
themeToggle.addEventListener('click', () => {
    const currentTheme = rootElement.getAttribute('data-theme');
    const nextTheme = currentTheme === 'dark' ? 'light' : 'dark';
    rootElement.setAttribute('data-theme', nextTheme);
    localStorage.setItem('portfolioTheme', nextTheme);
    updateThemeIcon(nextTheme);
});

// Highlight active nav links on scroll.
const navLinks = document.querySelectorAll('#navLinks .nav-link');
const sectionIds = Array.from(navLinks).map(link => link.getAttribute('href'));

function onScroll() {
    const scrollPosition = window.scrollY + window.innerHeight / 3;
    sectionIds.forEach((id, index) => {
        const section = document.querySelector(id);
        if (!section) return;
        const sectionTop = section.offsetTop;
        const sectionBottom = sectionTop + section.offsetHeight;
        if (scrollPosition >= sectionTop && scrollPosition < sectionBottom) {
            navLinks.forEach(link => link.classList.remove('active'));
            navLinks[index].classList.add('active');
        }
    });
}

window.addEventListener('scroll', onScroll);

// Smooth scroll support for nav links.
navLinks.forEach(link => {
    link.addEventListener('click', event => {
        event.preventDefault();
        const targetId = link.getAttribute('href');
        const targetSection = document.querySelector(targetId);
        if (targetSection) {
            targetSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
    });
});

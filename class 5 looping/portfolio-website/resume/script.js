const themeToggle = document.getElementById("themeToggle");
const root = document.documentElement;
const navLinks = document.querySelectorAll("#navLinks .nav-link");
const header = document.querySelector(".site-header");

// ==================== THEME ====================

function setTheme(theme) {
    root.setAttribute("data-theme", theme);
    localStorage.setItem("portfolioTheme", theme);
    updateThemeIcon(theme);
}

function updateThemeIcon(theme) {
    const icon = themeToggle.querySelector("i");

    icon.className =
        theme === "dark"
            ? "bi bi-sun-fill"
            : "bi bi-moon-fill";
}

// Load saved theme
const savedTheme = localStorage.getItem("portfolioTheme");

if (savedTheme) {
    setTheme(savedTheme);
} else {
    const prefersDark = window.matchMedia(
        "(prefers-color-scheme: dark)"
    ).matches;

    setTheme(prefersDark ? "dark" : "light");
}

// Toggle theme
themeToggle.addEventListener("click", () => {
    const currentTheme = root.getAttribute("data-theme");

    setTheme(
        currentTheme === "dark" ? "light" : "dark"
    );
});

// ==================== ACTIVE NAV ====================

const sections = document.querySelectorAll("section");

function activateNavLink() {
    let current = "";

    sections.forEach(section => {
        const sectionTop = section.offsetTop - 120;
        const sectionHeight = section.offsetHeight;

        if (
            window.scrollY >= sectionTop &&
            window.scrollY < sectionTop + sectionHeight
        ) {
            current = section.getAttribute("id");
        }
    });

    navLinks.forEach(link => {
        link.classList.remove("active");

        if (
            link.getAttribute("href") === `#${current}`
        ) {
            link.classList.add("active");
        }
    });
}

// ==================== SMOOTH SCROLL ====================

navLinks.forEach(link => {
    link.addEventListener("click", e => {
        e.preventDefault();

        const target = document.querySelector(
            link.getAttribute("href")
        );

        if (!target) return;

        const offset = header.offsetHeight;

        window.scrollTo({
            top: target.offsetTop - offset,
            behavior: "smooth"
        });
    });
});

// ==================== HEADER EFFECT ====================

function handleHeader() {
    if (window.scrollY > 50) {
        header.style.boxShadow =
            "0 8px 30px rgba(0,0,0,0.1)";
    } else {
        header.style.boxShadow = "none";
    }
}

// ==================== SCROLL EVENTS ====================

window.addEventListener("scroll", () => {
    activateNavLink();
    handleHeader();
});

// Initial calls
activateNavLink();
handleHeader();
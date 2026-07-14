const hamburger = document.querySelector(".hamburger");
const navlinks = document.querySelector(".nav-links");

if (hamburger && navlinks) {
    hamburger.addEventListener("click", () => {
        const isOpen = hamburger.classList.toggle("active");
        navlinks.classList.toggle("active");
        hamburger.setAttribute("aria-expanded", String(isOpen));
    });

    document.querySelectorAll(".nav-links a").forEach((link) => {
        link.addEventListener("click", () => {
            hamburger.classList.remove("active");
            navlinks.classList.remove("active");
            hamburger.setAttribute("aria-expanded", "false");
        });
    });
}
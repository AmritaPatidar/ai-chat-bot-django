document.addEventListener("DOMContentLoaded", () => {
    const reveals = document.querySelectorAll(".scroll-reveal");

    const scrollHandler = () => {
        for (let el of reveals) {
            const windowHeight = window.innerHeight;
            const elementTop = el.getBoundingClientRect().top;
            const elementVisible = 150;

            if (elementTop < windowHeight - elementVisible) {
                el.classList.add("active");
            }
        }
    };

    window.addEventListener("scroll", scrollHandler);
    scrollHandler(); // initial load
});

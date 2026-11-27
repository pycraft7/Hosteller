document.addEventListener("DOMContentLoaded", () => {
    const siteHeader = document.getElementById("siteHeader");
    const menuToggle = document.getElementById("menuToggle");
    const mobileDrawer = document.getElementById("mobileDrawer");
    const mobileCloseLinks = document.querySelectorAll(".mobile-close");

    // 1. Scroll shadow
    if (siteHeader) {
        window.addEventListener("scroll", () => {
            siteHeader.classList.toggle("is-scrolled", window.scrollY > 12);
        }, { passive: true });
    }

    // 2. Mobile Drawer Toggle
    function setMobileMenu(open) {
        if (!menuToggle || !mobileDrawer) return;
        menuToggle.setAttribute("aria-expanded", String(open));
        mobileDrawer.hidden = !open;
    }

    if (menuToggle && mobileDrawer) {
        menuToggle.addEventListener("click", () => {
            const isOpen = menuToggle.getAttribute("aria-expanded") === "true";
            setMobileMenu(!isOpen);
        });
    }

    mobileCloseLinks.forEach((link) => {
        link.addEventListener("click", () => setMobileMenu(false));
    });

    document.addEventListener("keydown", (e) => {
        if (e.key === "Escape") {
            setMobileMenu(false);
        }
    });

    window.addEventListener("resize", () => {
        if (window.innerWidth > 960) {
            setMobileMenu(false);
        }
    });

    // 3. Auto-hide login/logout & flash popups after 1 second
    const alerts = document.querySelectorAll(".messages-container .alert");
    if (alerts.length) {
        setTimeout(() => {
            alerts.forEach((el) => el.classList.add("is-hiding"));
            setTimeout(() => {
                const wrap = document.querySelector(".messages-container");
                if (wrap) wrap.remove();
            }, 240);
        }, 1000);
    }
});

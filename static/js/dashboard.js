document.addEventListener("DOMContentLoaded", () => {
    const navLinks = document.querySelectorAll(".dash-nav-link");
    const panels = document.querySelectorAll(".dash-panel");
    const heading = document.getElementById("dashHeading");
    const jumpBtns = document.querySelectorAll("[data-jump]");

    const TAB_TITLES = {
        overview: "Resident Overview",
        bookings: "Room & Booking Requests",
        payments: "Fee Ledger & Receipts",
        complaints: "Maintenance Tickets",
        visitors: "Visitor Passes",
        profile: "My Profile & Guardian Info",
    };

    function activateTab(tabName, pushHash = true) {
        if (!TAB_TITLES[tabName]) tabName = "overview";

        navLinks.forEach((link) => {
            const active = link.dataset.tab === tabName;
            link.classList.toggle("is-active", active);
            if (active) {
                link.setAttribute("aria-current", "page");
            } else {
                link.removeAttribute("aria-current");
            }
        });

        panels.forEach((panel) => {
            const match = panel.id === `panel-${tabName}`;
            panel.hidden = !match;
            panel.classList.toggle("is-active", match);
        });

        if (heading) {
            heading.textContent = TAB_TITLES[tabName];
        }

        if (pushHash && window.location.hash !== `#${tabName}`) {
            history.replaceState(null, "", `#${tabName}`);
        }
    }

    navLinks.forEach((link) => {
        link.addEventListener("click", (e) => {
            e.preventDefault();
            activateTab(link.dataset.tab);
        });
    });

    jumpBtns.forEach((btn) => {
        btn.addEventListener("click", () => {
            activateTab(btn.dataset.jump);
        });
    });

    // Respect URL hash on page load or after form submission redirect
    const initialHash = window.location.hash.replace("#", "").trim();
    activateTab(initialHash || "overview", false);

    // Initialize default minimum dates for dashboard forms
    const todayStr = new Date().toISOString().split("T")[0];
    ["dashMovein", "visDate"].forEach((id) => {
        const el = document.getElementById(id);
        if (el) {
            el.min = todayStr;
            if (!el.value) el.value = todayStr;
        }
    });

    // Auto-hide flash alert after 1 second
    const dashAlerts = document.querySelectorAll(".dash-alerts .dash-alert");
    if (dashAlerts.length) {
        setTimeout(() => {
            dashAlerts.forEach((el) => el.classList.add("is-hiding"));
            setTimeout(() => {
                const wrap = document.querySelector(".dash-alerts");
                if (wrap) wrap.remove();
            }, 240);
        }, 1000);
    }
});

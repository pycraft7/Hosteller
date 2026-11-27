// =================================================
// SECTION 2: DYNAMIC EDITORIAL HERO CONTROLLER
// =================================================
(() => {
    const heroSection = document.getElementById("heroSection");
    if (!heroSection) return;

    const slides = Array.from(heroSection.querySelectorAll(".hero-slide"));
    const tabs = Array.from(heroSection.querySelectorAll(".hero-tab"));
    const heroLead = document.getElementById("heroLead");
    const heroAvailability = document.getElementById("heroAvailability");
    const heroBookBtn = document.getElementById("heroBookBtn");
    const slideCounter = document.getElementById("slideCounter");
    const prevBtn = document.getElementById("heroPrev");
    const nextBtn = document.getElementById("heroNext");
    const heroMedia = document.getElementById("heroMedia");

    const SLIDE_DURATION = 6000;
    const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    let currentIndex = 0;
    let remainingTime = SLIDE_DURATION;
    let lastStartTime = Date.now();
    let timerId = null;
    let isPaused = false;

    function updateCopy(tab) {
        if (!tab || !heroLead || !heroAvailability || !heroBookBtn) return;
        const newLead = tab.dataset.lead;
        const newAvail = tab.dataset.availability;
        const roomKey = tab.dataset.room;

        heroLead.classList.add("is-fading");
        heroAvailability.classList.add("is-fading");

        setTimeout(() => {
            heroLead.textContent = newLead;
            heroAvailability.textContent = newAvail;
            heroBookBtn.dataset.selectedRoom = roomKey;
            heroLead.classList.remove("is-fading");
            heroAvailability.classList.remove("is-fading");
        }, 180);
    }

    function restartProgressBar(tab) {
        const bar = tab.querySelector(".tab-progress");
        if (!bar) return;
        bar.style.animation = "none";
        void bar.offsetWidth; // Force reflow
        bar.style.animation = "";
    }

    function goToSlide(index, resetTimer = true) {
        if (!slides.length) return;
        const nextIndex = (index + slides.length) % slides.length;
        currentIndex = nextIndex;

        slides.forEach((slide, i) => {
            slide.classList.toggle("is-active", i === nextIndex);
        });

        tabs.forEach((tab, i) => {
            const active = i === nextIndex;
            tab.classList.toggle("is-active", active);
            tab.setAttribute("aria-selected", String(active));
            if (active) {
                restartProgressBar(tab);
                updateCopy(tab);
            }
        });

        if (slideCounter) {
            const formatted = String(nextIndex + 1).padStart(2, "0");
            const total = String(slides.length).padStart(2, "0");
            slideCounter.textContent = `${formatted} / ${total}`;
        }

        if (resetTimer) {
            remainingTime = SLIDE_DURATION;
            if (!isPaused) startAutoPlay();
        }
    }

    function startAutoPlay() {
        if (prefersReducedMotion) return;
        clearTimeout(timerId);
        lastStartTime = Date.now();
        timerId = setTimeout(() => {
            goToSlide(currentIndex + 1, true);
        }, remainingTime);
    }

    function pauseAutoPlay() {
        if (isPaused || prefersReducedMotion) return;
        isPaused = true;
        clearTimeout(timerId);
        remainingTime = Math.max(400, remainingTime - (Date.now() - lastStartTime));
        heroSection.classList.add("is-paused");
    }

    function resumeAutoPlay() {
        if (!isPaused || prefersReducedMotion) return;
        isPaused = false;
        heroSection.classList.remove("is-paused");
        startAutoPlay();
    }

    // Tab buttons & Prev/Next
    tabs.forEach((tab, index) => {
        tab.addEventListener("click", () => {
            if (index !== currentIndex) goToSlide(index, true);
        });
    });

    if (prevBtn) prevBtn.addEventListener("click", () => goToSlide(currentIndex - 1, true));
    if (nextBtn) nextBtn.addEventListener("click", () => goToSlide(currentIndex + 1, true));

    // Pause on hover
    heroSection.addEventListener("mouseenter", pauseAutoPlay);
    heroSection.addEventListener("mouseleave", resumeAutoPlay);

    // Mobile swipe
    let touchStartX = 0;
    heroSection.addEventListener("touchstart", (e) => {
        touchStartX = e.changedTouches[0].clientX;
    }, { passive: true });

    heroSection.addEventListener("touchend", (e) => {
        const diff = e.changedTouches[0].clientX - touchStartX;
        if (Math.abs(diff) > 48) {
            goToSlide(diff < 0 ? currentIndex + 1 : currentIndex - 1, true);
        }
    }, { passive: true });

    // Subtle desktop parallax
    if (!prefersReducedMotion && heroMedia) {
        let ticking = false;
        window.addEventListener("scroll", () => {
            if (ticking || window.innerWidth <= 900) return;
            ticking = true;
            requestAnimationFrame(() => {
                const y = Math.min(window.scrollY, heroSection.offsetHeight);
                heroMedia.style.transform = `translate3d(0, ${y * 0.14}px, 0)`;
                ticking = false;
            });
        }, { passive: true });
    }

    // Start cycle
    startAutoPlay();
})();


// =================================================
// SECTION 3: ROOMS FILTER & CENTERED BLUR MODAL
// =================================================
(() => {
    const ROOMS = {
        single: {
            title: "Single Private",
            monthly: 14500,
            avail: "2 rooms open",
            photos: [
                { label: "Main Room", src: "/static/images/single sitter room.jpg" },
                { label: "Balcony & Desk", src: "/static/images/premiumroom.jpg" },
                { label: "Hostel View", src: "/static/images/background.jpg" }
            ],
            specs: [
                "Attached bathroom with 24/7 solar hot water",
                "Single bed, high-density mattress & clean bedding",
                "Dedicated window study desk, chair & personal wardrobe",
                "4 daily hygienic meals, high-speed Wi-Fi & laundry included"
            ]
        },
        two: {
            title: "2-Seater Sharing",
            monthly: 10500,
            avail: "3 beds open",
            photos: [
                { label: "Twin Room", src: "/static/images/double sitter room.jpg" },
                { label: "Premium View", src: "/static/images/premiumroom1.jpg" },
                { label: "Exterior", src: "/static/images/hostel.jpg" }
            ],
            specs: [
                "2 separate beds with individual reading lamps",
                "2 lockable steel wardrobes for personal security",
                "Sunlit room with balcony access & separate study desks",
                "4 daily hygienic meals, high-speed Wi-Fi & laundry included"
            ]
        },
        four: {
            title: "4-Seater Dorm",
            monthly: 8000,
            avail: "4 beds open",
            photos: [
                { label: "Dormitory", src: "/static/images/Foursitter.jpg" },
                { label: "Six Sharing", src: "/static/images/six sitter.jpg" },
                { label: "Study Hall", src: "/static/images/library.jpg" }
            ],
            specs: [
                "4 sturdy comfortable beds with individual storage lockers",
                "Direct 24/7 access to quiet top-floor study library",
                "Clean shared washrooms sanitized twice daily",
                "4 daily hygienic meals, high-speed Wi-Fi & laundry included"
            ]
        }
    };

    // Filter Pills
    const filterBtns = document.querySelectorAll(".filter-pill");
    const roomCards = document.querySelectorAll(".room-card");

    filterBtns.forEach((btn) => {
        btn.addEventListener("click", () => {
            const filter = btn.dataset.filter;
            filterBtns.forEach((b) => {
                const active = b === btn;
                b.classList.toggle("is-active", active);
                b.setAttribute("aria-pressed", String(active));
            });

            roomCards.forEach((card) => {
                const show = filter === "all" || card.dataset.category === filter;
                card.classList.toggle("is-hidden", !show);
                if (show) {
                    card.classList.remove("is-entering");
                    void card.offsetWidth;
                    card.classList.add("is-entering");
                }
            });
        });
    });

    // Centered Blur Modal
    const overlay = document.getElementById("roomModalOverlay");
    const closeBtn = document.getElementById("modalCloseBtn");
    const mainImg = document.getElementById("modalMainImg");
    const thumbsWrap = document.getElementById("modalThumbs");
    const bookBtn = document.getElementById("modalBookBtn");

    if (!overlay) return;

    const formatNPR = (n) => `Rs. ${n.toLocaleString("en-IN")}`;

    function openModal(key) {
        const room = ROOMS[key];
        if (!room) return;

        document.getElementById("modalAvail").textContent = room.avail;
        document.getElementById("modalTitle").textContent = room.title;
        document.getElementById("modalRate").textContent = `${formatNPR(room.monthly)} / mo`;
        document.getElementById("modalSpecs").innerHTML = room.specs.map((s) => `<li>${s}</li>`).join("");
        document.getElementById("mathRent").textContent = formatNPR(room.monthly);
        document.getElementById("mathTotal").textContent = formatNPR(room.monthly + 5500);

        if (mainImg) {
            mainImg.src = room.photos[0].src;
            mainImg.alt = room.title;
        }

        if (thumbsWrap) {
            thumbsWrap.innerHTML = room.photos
                .map(
                    (p, i) => `
              <button type="button" class="thumb-btn ${i === 0 ? "is-active" : ""}" data-src="${p.src}">
                <img src="${p.src}" alt="${p.label}" />
                <span>${p.label}</span>
              </button>
            `
                )
                .join("");

            thumbsWrap.querySelectorAll(".thumb-btn").forEach((thumb) => {
                thumb.addEventListener("click", () => {
                    if (mainImg) mainImg.src = thumb.dataset.src;
                    thumbsWrap.querySelectorAll(".thumb-btn").forEach((t) => t.classList.toggle("is-active", t === thumb));
                });
            });
        }

        overlay.hidden = false;
        requestAnimationFrame(() => overlay.classList.add("is-visible"));
        document.body.style.overflow = "hidden";
        if (closeBtn) closeBtn.focus();
    }

    function closeModal() {
        overlay.classList.remove("is-visible");
        setTimeout(() => {
            overlay.hidden = true;
            document.body.style.overflow = "";
        }, 200);
    }

    document.querySelectorAll("[data-modal-room]").forEach((el) => {
        el.addEventListener("click", () => openModal(el.dataset.modalRoom));
    });

    if (closeBtn) closeBtn.addEventListener("click", closeModal);
    overlay.addEventListener("click", (e) => {
        if (e.target === overlay) closeModal();
    });
    document.addEventListener("keydown", (e) => {
        if (e.key === "Escape" && !overlay.hidden) closeModal();
    });
})();


// =================================================
// SECTION 4: MENU ROUTINE TABS CONTROLLER
// =================================================
(() => {
    const menuTabs = document.querySelectorAll(".menu-tab-btn");
    const mealsGrid = document.getElementById("mealsGrid");
    if (!menuTabs.length || !mealsGrid) return;

    const MENUS = {
        weekday: [
            {
                time: "07:00 – 08:30 AM",
                img: "/static/images/meal_breakfast.jpg",
                title: "Morning Breakfast",
                desc: "Milk or black tea, boiled egg or chickpeas, roti or toast with butter and jam."
            },
            {
                time: "09:30 – 11:00 AM",
                img: "/static/images/meal_dalbhat.jpg",
                title: "Authentic Dal-Bhat",
                desc: "Basmati rice, slow-cooked daal, seasonal vegetables, saag, and tomato achar."
            },
            {
                time: "04:00 – 05:30 PM",
                img: "/static/images/meal_khaja.jpg",
                title: "Tea & Afternoon Khaja",
                desc: "Hot tea with vegetable chowmein, samosas, pakodas, or egg fried rice."
            },
            {
                time: "07:30 – 09:00 PM",
                img: "/static/images/meal_dinner.jpg",
                title: "Wholesome Dinner",
                desc: "Roti or rice, sabji, daal, plus Chicken Curry or Paneer twice weekly."
            }
        ],
        special: [
            {
                time: "07:00 – 08:30 AM",
                img: "/static/images/meal_breakfast.jpg",
                title: "Special Weekend Breakfast",
                desc: "Masala milk tea, hot Puri-Tarkari or Aloo Paratha with mint chutney and curd."
            },
            {
                time: "09:30 – 11:30 AM",
                img: "/static/images/meal_dalbhat.jpg",
                title: "Saturday Feast Lunch",
                desc: "Basmati Pulao, slow-cooked daal, fried fish or mushroom chilly, salad and papad."
            },
            {
                time: "04:00 – 05:30 PM",
                img: "/static/images/meal_khaja.jpg",
                title: "Snacks & Evening Tea",
                desc: "Steaming momos or crispy pakodas with ginger cardamom milk tea."
            },
            {
                time: "07:30 – 09:30 PM",
                img: "/static/images/meal_dinner.jpg",
                title: "Feast Curry Dinner",
                desc: "Nepali Chicken Curry or Shahi Paneer, Jeera rice, hot Phulka rotis and dessert."
            }
        ]
    };

    menuTabs.forEach(tab => {
        tab.addEventListener("click", () => {
            const dayKey = tab.dataset.day;
            menuTabs.forEach(t => {
                const active = t === tab;
                t.classList.toggle("is-active", active);
                t.setAttribute("aria-selected", String(active));
            });

            const items = MENUS[dayKey] || MENUS.weekday;
            mealsGrid.innerHTML = items.map((m, idx) => `
                <article class="meal-card is-entering" style="animation-delay: ${idx * 65}ms">
                    <img src="${m.img}" alt="${m.title}" class="meal-card-bg" width="400" height="240" loading="lazy">
                    <div class="meal-card-overlay">
                        <span class="meal-time-badge">${m.time}</span>
                        <h4>${m.title}</h4>
                        <p class="meal-desc">${m.desc}</p>
                    </div>
                </article>
            `).join("");
        });
    });
})();

// =================================================
// SECTION 5: GALLERY FILTER CONTROLLER
// =================================================
(() => {
    const filterBtns = document.querySelectorAll(".gal-filter");
    const galCards = document.querySelectorAll(".gal-card");
    if (!filterBtns.length || !galCards.length) return;

    filterBtns.forEach(btn => {
        btn.addEventListener("click", () => {
            const filter = btn.dataset.filter;
            filterBtns.forEach(b => {
                const active = b === btn;
                b.classList.toggle("is-active", active);
                b.setAttribute("aria-pressed", String(active));
            });

            let visibleIdx = 0;
            galCards.forEach(card => {
                const show = filter === "all" || card.dataset.category === filter;
                card.classList.toggle("is-hidden", !show);
                card.classList.remove("is-entering");
                if (show) {
                    void card.offsetWidth;
                    card.style.animationDelay = `${(visibleIdx % 4) * 55}ms`;
                    card.classList.add("is-entering");
                    visibleIdx += 1;
                }
            });
        });
    });
})();

// =================================================
// EDITORIAL PHOTO LIGHTBOX (FOOD, SECURITY, FACILITIES & GALLERY)
// =================================================
(() => {
    const overlay = document.getElementById("photoLightboxOverlay");
    const imgEl = document.getElementById("lightboxImg");
    const categoryEl = document.getElementById("lightboxCategory");
    const counterEl = document.getElementById("lightboxCounter");
    const titleEl = document.getElementById("lightboxTitle");
    const descEl = document.getElementById("lightboxDesc");
    const closeBtn = document.getElementById("lightboxCloseBtn");
    const prevBtn = document.getElementById("lightboxPrevBtn");
    const nextBtn = document.getElementById("lightboxNextBtn");
    if (!overlay || !imgEl) return;

    const SELECTOR = ".food-photo-card, .meal-card, .security-photo-card, .sec-card, .facility-photo-card, .gal-card";
    let activeList = [];
    let currentIdx = 0;

    function extractCardData(card) {
        const img = card.querySelector("img");
        const src = img ? (img.currentSrc || img.getAttribute("src")) : "";
        const badge = card.querySelector(".food-photo-badge, .meal-time-badge, .sec-photo-badge, .sec-card-tag, .fac-tag");
        const heading = card.querySelector("h4, figcaption strong");
        const desc = card.querySelector("p, figcaption span");
        return {
            src,
            alt: img ? img.alt : "",
            category: badge ? badge.textContent.trim() : "Campus Space",
            title: heading ? heading.textContent.trim() : "Hosteller Photo",
            desc: desc ? desc.textContent.trim() : ""
        };
    }

    function renderLightboxSlide(idx) {
        if (!activeList.length) return;
        currentIdx = (idx + activeList.length) % activeList.length;
        const item = activeList[currentIdx];
        imgEl.src = item.src;
        imgEl.alt = item.alt || item.title;
        if (categoryEl) categoryEl.textContent = item.category;
        if (titleEl) titleEl.textContent = item.title;
        if (descEl) descEl.textContent = item.desc;
        if (counterEl) {
            const cur = String(currentIdx + 1).padStart(2, "0");
            const tot = String(activeList.length).padStart(2, "0");
            counterEl.textContent = `${cur} / ${tot}`;
        }
        const single = activeList.length <= 1;
        if (prevBtn) prevBtn.hidden = single;
        if (nextBtn) nextBtn.hidden = single;
    }

    function openLightbox(clickedCard) {
        const container = clickedCard.closest(".gallery-grid, .security-layout-grid, .food-showcase-grid, .facility-cards-grid") || document;
        const siblings = Array.from(container.querySelectorAll(SELECTOR)).filter(el => !el.classList.contains("is-hidden"));
        activeList = siblings.map(extractCardData).filter(item => item.src);
        const targetIdx = Math.max(0, siblings.indexOf(clickedCard));
        renderLightboxSlide(targetIdx);

        overlay.hidden = false;
        requestAnimationFrame(() => overlay.classList.add("is-visible"));
        document.body.style.overflow = "hidden";
        if (closeBtn) closeBtn.focus();
    }

    function closeLightbox() {
        overlay.classList.remove("is-visible");
        setTimeout(() => {
            overlay.hidden = true;
            document.body.style.overflow = "";
        }, 200);
    }

    document.addEventListener("click", e => {
        const card = e.target.closest(SELECTOR);
        if (!card) return;
        openLightbox(card);
    });

    document.addEventListener("keydown", e => {
        if (overlay.hidden) {
            if ((e.key === "Enter" || e.key === " ") && e.target.matches && e.target.matches(SELECTOR)) {
                e.preventDefault();
                openLightbox(e.target);
            }
            return;
        }
        if (e.key === "Escape") closeLightbox();
        if (e.key === "ArrowLeft") renderLightboxSlide(currentIdx - 1);
        if (e.key === "ArrowRight") renderLightboxSlide(currentIdx + 1);
    });

    if (closeBtn) closeBtn.addEventListener("click", closeLightbox);
    if (prevBtn) prevBtn.addEventListener("click", () => renderLightboxSlide(currentIdx - 1));
    if (nextBtn) nextBtn.addEventListener("click", () => renderLightboxSlide(currentIdx + 1));
    overlay.addEventListener("click", e => {
        if (e.target === overlay) closeLightbox();
    });
})();

// =================================================
// SECTION 8: FAQ ACCORDION CONTROLLER
// =================================================
(() => {
    const faqQuestions = document.querySelectorAll(".faq-question");
    if (!faqQuestions.length) return;

    faqQuestions.forEach(btn => {
        btn.addEventListener("click", () => {
            const item = btn.closest(".faq-item");
            const isOpen = item.classList.contains("is-open");

            // Close all items
            document.querySelectorAll(".faq-item").forEach(i => {
                i.classList.remove("is-open");
                const q = i.querySelector(".faq-question");
                if (q) q.setAttribute("aria-expanded", "false");
            });

            // Toggle clicked item
            if (!isOpen) {
                item.classList.add("is-open");
                btn.setAttribute("aria-expanded", "true");
            }
        });
    });
})();

// =================================================
// SECTION 9: QUICK VISIT DATE INITIALIZER
// =================================================
(() => {
    const dateInput = document.getElementById("ctaDate");
    if (!dateInput) return;

    const today = new Date();
    const tomorrow = new Date(today);
    tomorrow.setDate(tomorrow.getDate() + 1);

    const pad = n => String(n).padStart(2, "0");
    const minStr = `${today.getFullYear()}-${pad(today.getMonth() + 1)}-${pad(today.getDate())}`;
    const defaultStr = `${tomorrow.getFullYear()}-${pad(tomorrow.getMonth() + 1)}-${pad(tomorrow.getDate())}`;

    dateInput.min = minStr;
    if (!dateInput.value) {
        dateInput.value = defaultStr;
    }
})();

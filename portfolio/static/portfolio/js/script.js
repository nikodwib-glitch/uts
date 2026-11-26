
// ==========================================
// NIKO PORTFOLIO - INTERACTIVE EFFECTS
// ==========================================

// 1. HAMBURGER MENU
const menuButton = document.getElementById("menu");
const navLinks = document.getElementById("links");

if (menuButton && navLinks) {
    menuButton.addEventListener("click", () => {
        const opened = navLinks.classList.toggle("open");
        menuButton.setAttribute("aria-expanded", String(opened));
    });

    navLinks.querySelectorAll("a").forEach(link => {
        link.addEventListener("click", () => {
            navLinks.classList.remove("open");
            menuButton.setAttribute("aria-expanded", "false");
        });
    });
}

// 2. CURSOR SPOTLIGHT
if (window.matchMedia("(pointer: fine)").matches) {
    document.addEventListener("mousemove", (e) => {
        document.body.style.setProperty("--mouse-x", `${e.clientX}px`);
        document.body.style.setProperty("--mouse-y", `${e.clientY}px`);
    });
}

// 3. CURSOR DOT
if (window.matchMedia("(pointer: fine)").matches) {
    const cursor = document.createElement("div");
    cursor.className = "custom-cursor";
    document.body.appendChild(cursor);

    document.addEventListener("mousemove", (e) => {
        cursor.style.left = `${e.clientX}px`;
        cursor.style.top = `${e.clientY}px`;
    });
}

// 4. SCROLL REVEAL
const revealElements = document.querySelectorAll(
    "section, .card, .item, .project-card, .skill-card"
);

revealElements.forEach(element => {
    element.classList.add("reveal");
});

const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add("visible");
            revealObserver.unobserve(entry.target);
        }
    });
}, {
    threshold: 0.12
});

revealElements.forEach(element => revealObserver.observe(element));

// 5. 3D CARD TILT
if (window.matchMedia("(pointer: fine)").matches) {
    document.querySelectorAll(".card, .project-card, .skill-card").forEach(card => {
        card.addEventListener("mousemove", (e) => {
            const rect = card.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;

            const rotateX = ((y / rect.height) - 0.5) * -8;
            const rotateY = ((x / rect.width) - 0.5) * 8;

            card.style.transform =
                `perspective(800px) rotateX(${rotateX}deg) rotateY(${rotateY}deg)`;
        });

        card.addEventListener("mouseleave", () => {
            card.style.transform = "";
        });
    });
}

// 6. MAGNETIC BUTTON
if (window.matchMedia("(pointer: fine)").matches) {
    document.querySelectorAll(".btn, .connect").forEach(button => {
        button.addEventListener("mousemove", (e) => {
            const rect = button.getBoundingClientRect();
            const x = e.clientX - rect.left - rect.width / 2;
            const y = e.clientY - rect.top - rect.height / 2;

            button.style.transform =
                `translate(${x * 0.12}px, ${y * 0.12}px)`;
        });

        button.addEventListener("mouseleave", () => {
            button.style.transform = "";
        });
    });
}

// 7. CONFIRM DELETE
document.querySelectorAll("[data-confirm]").forEach(form => {
    form.addEventListener("submit", (event) => {
        if (!window.confirm(form.dataset.confirm)) {
            event.preventDefault();
        }
    });
});
document.querySelectorAll(".skill-fill").forEach((bar) => {
    const width = Number(bar.dataset.width);
    bar.style.width = `${Math.min(100, Math.max(0, width))}%`;
});
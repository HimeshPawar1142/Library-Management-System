// ── Library Management System - Main JS ──────────────────────────────────

// Mobile sidebar toggle
document.addEventListener('DOMContentLoaded', () => {
    const menuBtn = document.querySelector('.mobile-menu-btn');
    const sidebar = document.querySelector('.sidebar');
    const overlay = document.querySelector('.sidebar-overlay');

    if (menuBtn) {
        menuBtn.addEventListener('click', () => {
            sidebar.classList.toggle('open');
            overlay.classList.toggle('open');
        });
    }

    if (overlay) {
        overlay.addEventListener('click', () => {
            sidebar.classList.remove('open');
            overlay.classList.remove('open');
        });
    }

    // Auto-hide flash messages
    const flashMessages = document.querySelectorAll('.flash-message');
    flashMessages.forEach(msg => {
        setTimeout(() => {
            msg.style.opacity = '0';
            msg.style.transform = 'translateY(-10px)';
            setTimeout(() => msg.remove(), 300);
        }, 5000);
    });

    // Flash close buttons
    document.querySelectorAll('.flash-close').forEach(btn => {
        btn.addEventListener('click', () => {
            const msg = btn.closest('.flash-message');
            msg.style.opacity = '0';
            msg.style.transform = 'translateY(-10px)';
            setTimeout(() => msg.remove(), 300);
        });
    });

    // Animate stat values on load
    const statValues = document.querySelectorAll('.stat-value[data-target]');
    statValues.forEach(el => {
        const target = parseInt(el.getAttribute('data-target'));
        animateCounter(el, 0, target, 800);
    });

    // Animate genre bars
    setTimeout(() => {
        document.querySelectorAll('.genre-bar-fill').forEach(bar => {
            const width = bar.getAttribute('data-width');
            bar.style.width = width + '%';
        });
    }, 300);

    // Confirm delete actions
    document.querySelectorAll('.delete-form').forEach(form => {
        form.addEventListener('submit', (e) => {
            if (!confirm('Are you sure you want to delete this? This action cannot be undone.')) {
                e.preventDefault();
            }
        });
    });

    // Confirm return actions
    document.querySelectorAll('.return-form').forEach(form => {
        form.addEventListener('submit', (e) => {
            if (!confirm('Confirm returning this book?')) {
                e.preventDefault();
            }
        });
    });

    // Live search for books API
    const liveSearch = document.querySelector('#live-search');
    const searchResults = document.querySelector('#search-results');
    if (liveSearch && searchResults) {
        let debounceTimer;
        liveSearch.addEventListener('input', () => {
            clearTimeout(debounceTimer);
            debounceTimer = setTimeout(() => {
                const q = liveSearch.value.trim();
                if (q.length < 2) {
                    searchResults.innerHTML = '';
                    searchResults.style.display = 'none';
                    return;
                }
                fetch(`/api/search?q=${encodeURIComponent(q)}`)
                    .then(r => r.json())
                    .then(data => {
                        if (data.length === 0) {
                            searchResults.innerHTML = '<div class="search-result-item">No results found</div>';
                        } else {
                            searchResults.innerHTML = data.map(b => `
                                <a href="/books/${b.id}" class="search-result-item">
                                    <span class="search-result-title">${b.title}</span>
                                    <span class="search-result-author">${b.author}</span>
                                    <span class="badge ${b.available > 0 ? 'badge-success' : 'badge-danger'}">${b.available > 0 ? 'Available' : 'Unavailable'}</span>
                                </a>
                            `).join('');
                        }
                        searchResults.style.display = 'block';
                    });
            }, 300);
        });

        // Close search results on click outside
        document.addEventListener('click', (e) => {
            if (!liveSearch.contains(e.target) && !searchResults.contains(e.target)) {
                searchResults.style.display = 'none';
            }
        });
    }
});

function animateCounter(el, start, end, duration) {
    const range = end - start;
    const startTime = performance.now();

    function update(currentTime) {
        const elapsed = currentTime - startTime;
        const progress = Math.min(elapsed / duration, 1);
        const eased = 1 - Math.pow(1 - progress, 3); // ease out cubic
        const current = Math.round(start + range * eased);
        el.textContent = current;

        if (progress < 1) {
            requestAnimationFrame(update);
        }
    }

    requestAnimationFrame(update);
}

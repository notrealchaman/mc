import re

# ==================== HTML ====================
with open('/home/user/server-site/index.html', 'r') as f:
    html = f.read()

# Remove background image layers
html = re.sub(r'<div class="bg-layer.*?></div>', '', html)
html = re.sub(r'<div class="bg-vignette"></div>', '', html)

# Insert theme toggle button next to login button
if 'id="themeToggle"' not in html:
    html = html.replace('<button class="nav-cta login-toggle"', 
                        '<button id="themeToggle" class="theme-toggle" title="Toggle Theme">☀️</button>\n        <button class="nav-cta login-toggle"')

# Ensure WELCOME TO THE OFFICIAL / NAMASTE MC STORE text
html = re.sub(
    r'<p class="welcome-sub">.*?</p>\s*<h2 class="welcome-title">.*?</h2>',
    r'<p class="welcome-sub">WELCOME TO THE OFFICIAL</p>\n              <h2 class="welcome-title">NAMASTE MC STORE</h2>',
    html, flags=re.IGNORECASE|re.DOTALL
)

with open('/home/user/server-site/index.html', 'w') as f:
    f.write(html)

# ==================== CSS ====================
with open('/home/user/server-site/styles.css', 'r') as f:
    css = f.read()

# Define robust light and dark themes
theme_css = """
/* =========================================================
   CLEAN LIGHT / DARK THEME SYSTEM
========================================================= */

/* Base Light Theme Variables */
:root {
    --theme-bg: #f4f6f8;
    --theme-surface: rgba(255, 255, 255, 0.85);
    --theme-border: rgba(0, 0, 0, 0.08);
    --theme-text: #0f172a;
    --theme-muted: #64748b;
    --theme-accent: #ef4444;
    --theme-shadow: 0 12px 35px rgba(0, 0, 0, 0.06);
    --theme-glow: rgba(239, 68, 68, 0.2);
}

/* Dark Theme Variables */
[data-theme="dark"] {
    --theme-bg: #09090b;
    --theme-surface: rgba(18, 18, 20, 0.75);
    --theme-border: rgba(255, 255, 255, 0.08);
    --theme-text: #f8fafc;
    --theme-muted: #94a3b8;
    --theme-shadow: 0 12px 35px rgba(0, 0, 0, 0.4);
    --theme-glow: rgba(239, 68, 68, 0.4);
}

/* Hide all old image backgrounds completely */
.site-bg { background: var(--theme-bg) !important; transition: background 0.4s ease; }
.bg-one, .bg-two, .bg-three, .bg-vignette { display: none !important; background-image: none !important; }
.voxel-grid { opacity: 0.04 !important; }

/* Apply Base Theme Colors */
body {
    background: var(--theme-bg) !important;
    color: var(--theme-text) !important;
    transition: background 0.4s ease, color 0.4s ease;
}

/* Typography Overrides */
.minecraft-title, h1, h2, h3, h4, .welcome-title, .global-store-head h2, .currentCategoryTitle {
    color: var(--theme-text) !important;
}
.welcome-title { font-weight: 900 !important; letter-spacing: 1px !important; }
p, .muted, .welcome-desc {
    color: var(--theme-muted) !important;
}

/* Card & Surface Overrides (Glassmorphism adapting to theme) */
.glass-card, .staff-card, .donation-method-card, .donation-info-card, .donation-qr-card, .rule-card, .vote-detail-card, .announcement, .support-category-card, .cart-sticky, .login-box, .payment-box, .join-panel-pro, .social-panel-pro, .event-card, .reward-card, .event-banner, .store-sidebar, .store-welcome-panel, .store-product, .navbar {
    background: var(--theme-surface) !important;
    border-color: var(--theme-border) !important;
    box-shadow: var(--theme-shadow) !important;
    backdrop-filter: blur(16px) !important;
    -webkit-backdrop-filter: blur(16px) !important;
    transition: transform 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease, background 0.4s ease !important;
}

.glass-card:hover, .staff-card:hover, .rule-card:hover, .store-product:hover {
    border-color: var(--theme-accent) !important;
    box-shadow: 0 16px 40px var(--theme-shadow), 0 0 20px var(--theme-glow) !important;
    transform: translateY(-4px) !important;
}

/* Tabs & Links */
.vertical-tabs button, .nav-link {
    color: var(--theme-text) !important;
}
.vertical-tabs button:hover {
    background: rgba(128, 128, 128, 0.1) !important;
}
.vertical-tabs button.active {
    color: var(--theme-text) !important;
    border-color: var(--theme-accent) !important;
    background: linear-gradient(90deg, var(--theme-glow), transparent) !important;
}

/* Theme Toggle Button */
.theme-toggle {
    background: var(--theme-surface);
    border: 1px solid var(--theme-border);
    color: var(--theme-text);
    border-radius: 50%;
    width: 42px; height: 42px;
    display: inline-flex; align-items: center; justify-content: center;
    cursor: pointer;
    font-size: 18px;
    margin-right: 12px;
    box-shadow: var(--theme-shadow);
    transition: all 0.3s ease;
}
.theme-toggle:hover {
    transform: scale(1.1) rotate(15deg);
    border-color: var(--theme-accent);
}

/* Form Inputs */
input[type="text"], input[type="file"] {
    background: var(--theme-surface) !important;
    border: 1px solid var(--theme-border) !important;
    color: var(--theme-text) !important;
}
"""

css += "\n" + theme_css

with open('/home/user/server-site/styles.css', 'w') as f:
    f.write(css)

# ==================== JS ====================
with open('/home/user/server-site/script.js', 'r') as f:
    js = f.read()

# Add theme toggle logic
theme_logic = """
// Theme Toggle Logic
document.addEventListener('DOMContentLoaded', () => {
    const themeToggle = document.getElementById('themeToggle');
    const currentTheme = localStorage.getItem('theme') || 'dark';
    document.documentElement.setAttribute('data-theme', currentTheme);
    if(themeToggle) {
        themeToggle.innerHTML = currentTheme === 'dark' ? '☀️' : '🌙';
        themeToggle.addEventListener('click', () => {
            let theme = document.documentElement.getAttribute('data-theme');
            let newTheme = theme === 'dark' ? 'light' : 'dark';
            document.documentElement.setAttribute('data-theme', newTheme);
            localStorage.setItem('theme', newTheme);
            themeToggle.innerHTML = newTheme === 'dark' ? '☀️' : '🌙';
        });
    }
});
"""

if "Theme Toggle Logic" not in js:
    js += "\n" + theme_logic

# Update Particles to respond to Light/Dark Mode
# Find the ctx.fillStyle assignment for particles and replace it to check data-theme dynamically
js = re.sub(
    r'ctx\.fillStyle = `hsla\(\$\{140 \+ Math\.random\(\)\*60\}, 100%, 65%, \$\{p\.alpha\}\)`;',
    r'''
    const isDark = document.documentElement.getAttribute('data-theme') !== 'light';
    const l = isDark ? 65 : 40;
    ctx.fillStyle = `hsla(${140 + Math.random()*60}, 100%, ${l}%, ${p.alpha})`;
    ''',
    js
)

with open('/home/user/server-site/script.js', 'w') as f:
    f.write(js)


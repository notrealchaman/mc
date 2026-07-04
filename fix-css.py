import re

with open('/home/user/server-site/styles.css', 'r') as f:
    css = f.read()

# I will strip out the "CLEAN LIGHT / DARK THEME SYSTEM" block and append the new Anime Nature Vibe theme.
split_index = css.find('/* =========================================================\n   CLEAN LIGHT / DARK THEME SYSTEM')
if split_index != -1:
    css = css[:split_index]

new_theme = """
/* =========================================================
   ANIME NATURE VIBE THEME
========================================================= */

/* Use the new fox anime background */
.site-bg {
    background: url('assets/fox-bg.png') center/cover fixed !important;
}
.site-bg::after {
    content: '';
    position: absolute;
    inset: 0;
    /* Soft dark vignette to ensure text readability while keeping the warm sunlight vibe */
    background: radial-gradient(circle at center, rgba(20, 30, 15, 0.4) 0%, rgba(10, 20, 5, 0.85) 100%) !important;
    pointer-events: none;
}
.bg-one, .bg-two, .bg-three, .bg-vignette, .voxel-grid { display: none !important; background-image: none !important; }

/* Apply Base Theme Colors */
body, html {
    background: transparent !important;
    color: #f4fcf0 !important;
}

/* Typography Overrides */
.minecraft-title, h1, h2, h3, h4, .global-store-head h2, .currentCategoryTitle {
    color: #fcfdfa !important;
    text-shadow: 0 4px 15px rgba(0, 0, 0, 0.6) !important;
    font-family: 'Inter', system-ui, sans-serif !important;
}
p, .muted, .welcome-desc {
    color: #bdcbb4 !important;
}
.eyebrow { color: #facc15 !important; }

/* Card & Surface Overrides (Nature Glassmorphism) */
.glass-card, .staff-card, .donation-method-card, .donation-info-card, .donation-qr-card, .rule-card, .vote-detail-card, .announcement, .support-category-card, .cart-sticky, .login-box, .payment-box, .join-panel-pro, .social-panel-pro, .event-card, .reward-card, .event-banner, .store-sidebar, .store-product, .navbar {
    background: rgba(18, 28, 14, 0.65) !important;
    border: 1px solid rgba(250, 214, 100, 0.15) !important;
    box-shadow: 0 16px 40px rgba(0, 0, 0, 0.4) !important;
    backdrop-filter: blur(16px) !important;
    -webkit-backdrop-filter: blur(16px) !important;
    color: #f4fcf0 !important;
    transition: transform 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease !important;
    border-radius: 16px !important;
}

.glass-card:hover, .staff-card:hover, .rule-card:hover, .store-product:hover {
    border-color: rgba(250, 214, 100, 0.5) !important;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.6), 0 0 25px rgba(250, 214, 100, 0.15) !important;
    transform: translateY(-5px) !important;
}

/* Navbar */
.navbar {
    background: rgba(15, 22, 10, 0.75) !important;
    border-bottom: 1px solid rgba(250, 214, 100, 0.1) !important;
}
.nav-link { color: #bdcbb4 !important; }
.nav-link.active, .nav-link:hover { color: #facc15 !important; }

/* Glow Buttons (Warm Sunlight/Amber style) */
.glow-btn {
    background: linear-gradient(135deg, #f59e0b, #ea580c) !important;
    color: #fff !important;
    border: none !important;
    box-shadow: 0 4px 15px rgba(245, 158, 11, 0.4), inset 0 -3px 0 rgba(0,0,0,0.2) !important;
    font-weight: 900 !important;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    border-radius: 12px !important;
}
.glow-btn:hover {
    background: linear-gradient(135deg, #fbbf24, #f97316) !important;
    box-shadow: 0 8px 25px rgba(245, 158, 11, 0.6), inset 0 -3px 0 rgba(0,0,0,0.1) !important;
}

/* Ghost Buttons (White/Green tint) */
.ghost-btn {
    background: rgba(250, 214, 100, 0.1) !important;
    color: #facc15 !important;
    border: 1px solid rgba(250, 214, 100, 0.3) !important;
}
.ghost-btn:hover {
    background: rgba(250, 214, 100, 0.2) !important;
}

/* Tabs & Links */
.vertical-tabs button, .nav-link {
    color: #f4fcf0 !important;
}
.vertical-tabs button:hover {
    background: rgba(250, 214, 100, 0.05) !important;
}
.vertical-tabs button.active {
    color: #facc15 !important;
    border-left-color: #f59e0b !important;
    border-bottom-color: transparent !important;
    background: linear-gradient(90deg, rgba(245, 158, 11, 0.15), transparent) !important;
}

/* Store Specifics */
.store-sidebar h3 { color: #facc15 !important; }
.product-tag.common { background: #84cc16 !important; } /* Lime green */
.product-tag.rare { background: #3b82f6 !important; }   /* Blue */
.product-tag.epic { background: #8b5cf6 !important; }   /* Purple */
.product-tag.mythic { background: #f59e0b !important; } /* Gold */

.product-price { color: #facc15 !important; }
.product-top strong {
    background: rgba(245, 158, 11, 0.15) !important;
    color: #facc15 !important;
    border-color: rgba(245, 158, 11, 0.3) !important;
}
.product-actions .info-btn {
    background: rgba(250, 214, 100, 0.1) !important;
    color: #facc15 !important;
    border-color: rgba(250, 214, 100, 0.2) !important;
}

/* Login Toggle (Natural vibe) */
.nav-cta.login-toggle {
    background: rgba(250, 214, 100, 0.1) !important;
    border-color: rgba(250, 214, 100, 0.3) !important;
    color: #facc15 !important;
    box-shadow: none !important;
}
.nav-cta.login-toggle:hover {
    background: rgba(250, 214, 100, 0.2) !important;
    box-shadow: 0 0 20px rgba(250, 214, 100, 0.2) !important;
}
.nav-cta.login-toggle.logged-in {
    background: rgba(239, 68, 68, 0.1) !important;
    border-color: rgba(239, 68, 68, 0.4) !important;
    color: #f87171 !important;
}

/* Footer Styling matching the Vibe */
.site-footer {
    background: rgba(15, 20, 12, 0.8) !important;
    backdrop-filter: blur(20px) !important;
    -webkit-backdrop-filter: blur(20px) !important;
    border-top: 1px solid rgba(250, 214, 100, 0.15) !important;
    padding: 60px 20px 20px !important;
    color: #bdcbb4 !important;
    font-size: 15px;
    margin-top: 60px;
}
.footer-main {
    max-width: 1200px;
    margin: 0 auto;
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 40px;
    margin-bottom: 40px;
    text-align: center;
}
.footer-main h4 {
    color: #f4fcf0 !important;
    font-size: 18px;
    margin-bottom: 16px;
    text-transform: uppercase;
    letter-spacing: 1px;
}
.footer-main p {
    margin-bottom: 12px;
    line-height: 1.6;
}
.footer-main a {
    color: #facc15 !important;
    text-decoration: none;
    transition: color 0.2s;
    font-weight: 800;
}
.footer-main a:hover {
    color: #f59e0b !important;
}
.footer-legal {
    max-width: 1200px;
    margin: 0 auto;
    padding-top: 20px;
    border-top: 1px solid rgba(250, 214, 100, 0.1);
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 20px;
    font-size: 13px;
    color: #8fa385 !important;
}

@media (max-width: 768px) {
    .footer-main { grid-template-columns: 1fr; }
    .footer-legal { flex-direction: column; text-align: center; }
}
"""

css += new_theme

with open('/home/user/server-site/styles.css', 'w') as f:
    f.write(css)

import re

with open('/home/user/server-site/styles.css', 'r') as f:
    css = f.read()

# Strip out the recent light/white mode additions from the bottom of the file
# We'll cut it off before the first /* Completely visible background */ or /* Restore clean white theme overrides */
split_index_1 = css.find('/* Completely visible background, overriding earlier rules */')
split_index_2 = css.find('/* Restore clean white theme overrides */')

split_index = -1
if split_index_1 != -1 and split_index_2 != -1:
    split_index = min(split_index_1, split_index_2)
elif split_index_1 != -1:
    split_index = split_index_1
elif split_index_2 != -1:
    split_index = split_index_2

if split_index != -1:
    css = css[:split_index]

dark_theme_css = """
/* =========================================================
   PREMIUM DARK THEME UPGRADE
========================================================= */

/* Dark Backgrounds */
body { background: #060907 !important; color: #d1dcd5 !important; }
.site-bg { background: transparent !important; }
.bg-one { 
    background-image: url('assets/namaste-bg.jpg') !important;
    opacity: 0.35 !important; 
    filter: brightness(0.6) saturate(1.2) contrast(1.1) !important; 
    mix-blend-mode: normal !important;
    animation: bgFloat 40s ease-in-out infinite alternate !important;
}
.bg-two, .bg-three { display: none !important; }
.bg-vignette { 
    background: linear-gradient(180deg, rgba(0,0,0,0) 0%, rgba(6,9,7,0.6) 60%, rgba(6,9,7,1) 100%) !important; 
}
.voxel-grid { opacity: 0.05 !important; }

/* Global Text Colors for Dark Theme */
.minecraft-title, h2, h3, .glowing-title, .hero-side h3, .glass-card h3, .rule-card h3, .donation-info-card h2, .donation-qr-card h2, .donation-method-card h2, .vote-heading-clean h2, .store-category-head h2 {
    color: #ffffff !important;
    text-shadow: 0 4px 15px rgba(0,0,0,0.3) !important;
}
.muted { color: #a1b8ab !important; }
.eyebrow { color: #20c76b !important; }

/* Page Hero Backgrounds */
.page-hero, .staff-hero-clean, .support-hero-pro, .donation-hero, .store-hero {
    background: rgba(0,0,0,0) !important; /* letting the main background show */
}

/* Navbar */
.navbar {
    background: rgba(6, 9, 7, 0.7) !important;
    backdrop-filter: blur(24px) !important;
    -webkit-backdrop-filter: blur(24px) !important;
    border: 1px solid rgba(255, 255, 255, 0.05) !important;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5) !important;
}
.nav-link { color: #a1b8ab !important; }
.nav-link.active, .nav-link:hover { color: #ffffff !important; }

/* Premium Dark Glassmorphism Cards with Gradient Borders */
.glass-card, .store-product, .staff-card, .donation-method-card, .donation-info-card, .donation-qr-card, .rule-card, .vote-detail-card, .announcement, .support-category-card, .cart-sticky, .login-box, .payment-box, .join-panel-pro, .social-panel-pro, .event-card, .reward-card, .event-banner {
    background: rgba(12, 18, 14, 0.65) !important;
    backdrop-filter: blur(20px) !important;
    -webkit-backdrop-filter: blur(20px) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.4) !important;
    color: #d1dcd5 !important;
    position: relative;
    overflow: hidden;
    transition: transform 0.4s ease, box-shadow 0.4s ease, border-color 0.4s ease;
}

/* Interactive Hover States */
.glass-card:hover, .store-product:hover, .staff-card:hover, .rule-card:hover {
    border-color: rgba(32, 199, 107, 0.3) !important;
    box-shadow: 0 25px 60px rgba(0, 0, 0, 0.6), 0 0 20px rgba(32, 199, 107, 0.15) !important;
    z-index: 10;
}

/* Gradient Borders effect using before pseudo-element */
.glass-card::before, .store-product::before, .staff-card::before {
    content: "";
    position: absolute;
    inset: 0;
    border-radius: inherit;
    padding: 1px;
    background: linear-gradient(135deg, rgba(32, 199, 107, 0.4), transparent 40%, transparent 60%, rgba(19, 184, 214, 0.4));
    -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
    -webkit-mask-composite: xor;
    mask-composite: exclude;
    pointer-events: none;
    opacity: 0.5;
    transition: opacity 0.4s ease;
}
.glass-card:hover::before, .store-product:hover::before, .staff-card:hover::before {
    opacity: 1;
}

/* Animated Store Items */
@keyframes floatStoreItem {
    0% { transform: translateY(0); filter: drop-shadow(0 10px 15px rgba(0,0,0,0.4)); }
    50% { transform: translateY(-8px); filter: drop-shadow(0 20px 25px rgba(32, 199, 107, 0.25)); }
    100% { transform: translateY(0); filter: drop-shadow(0 10px 15px rgba(0,0,0,0.4)); }
}
.store-product .product-img {
    animation: floatStoreItem 4s ease-in-out infinite;
    background: transparent !important;
    width: 100px;
    height: 100px;
    margin-bottom: 20px;
}
.store-product:nth-child(even) .product-img {
    animation-delay: -2s;
}

/* Store Typography & Layout */
.store-product {
    padding: 30px 24px !important;
    display: flex !important;
    flex-direction: column !important;
    align-items: center !important;
    text-align: center !important;
    border-radius: 24px !important;
}
.product-top strong {
    background: rgba(32, 199, 107, 0.15) !important;
    color: #20c76b !important;
    padding: 8px 16px;
    border-radius: 999px;
    font-size: 18px !important;
    border: 1px solid rgba(32, 199, 107, 0.2);
}
.store-product h3 { margin: 16px 0 8px; font-size: 24px; font-weight: 900; }
.store-product .glow-btn { width: 100%; margin-top: auto; }

.featured-product {
    border: 1px solid rgba(32, 199, 107, 0.5) !important;
    box-shadow: 0 0 30px rgba(32, 199, 107, 0.1) !important;
}
.featured-product::after {
    content: 'Best Value';
    position: absolute;
    top: -12px;
    background: linear-gradient(135deg, #20c76b, #13b8d6);
    color: #031013;
    padding: 4px 14px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 900;
    text-transform: uppercase;
    box-shadow: 0 4px 15px rgba(32, 199, 107, 0.4);
}

/* Glow Buttons (Premium Style) */
.glow-btn {
    background: linear-gradient(135deg, #20c76b, #13b8d6) !important;
    color: #031013 !important;
    border: none !important;
    box-shadow: 0 0 20px rgba(32, 199, 107, 0.3), inset 0 -3px 0 rgba(0,0,0,0.15) !important;
    font-weight: 900 !important;
}
.glow-btn:hover {
    box-shadow: 0 0 35px rgba(32, 199, 107, 0.5), inset 0 -3px 0 rgba(0,0,0,0.15) !important;
    transform: translateY(-3px) scale(1.02);
}

/* Improved Login / Logout Button Colors */
.nav-cta.login-toggle {
    background: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(32, 199, 107, 0.4) !important;
    color: #ffffff !important;
    box-shadow: 0 0 15px rgba(32, 199, 107, 0.1) !important;
    border-radius: 999px !important;
    padding: 10px 20px !important;
    transition: all 0.3s ease;
}
.nav-cta.login-toggle:hover {
    background: rgba(32, 199, 107, 0.15) !important;
    box-shadow: 0 0 25px rgba(32, 199, 107, 0.3) !important;
}
.nav-cta.login-toggle.logged-in {
    background: linear-gradient(135deg, rgba(244, 183, 53, 0.15), rgba(244, 183, 53, 0.05)) !important;
    border-color: rgba(244, 183, 53, 0.5) !important;
    box-shadow: 0 0 20px rgba(244, 183, 53, 0.15) !important;
}
.nav-cta.login-toggle.logged-in:hover {
    box-shadow: 0 0 30px rgba(244, 183, 53, 0.3) !important;
}

/* Other Tweaks for Dark Theme */
.ghost-btn {
    background: rgba(255,255,255,0.05) !important;
    color: #fff !important;
    border: 1px solid rgba(255,255,255,0.2) !important;
}
.ghost-btn:hover { background: rgba(255,255,255,0.1) !important; }

.copy-box {
    background: rgba(0,0,0,0.4) !important;
    border-color: rgba(32, 199, 107, 0.3) !important;
}
.copy-box code { color: #20c76b !important; }

.footer-main, .footer-legal {
    background: transparent !important;
    color: #a1b8ab !important;
    border-top: 1px solid rgba(255,255,255,0.05) !important;
}
.footer-main h4 { color: #fff !important; }

/* Footer Wrapper Background Setup */
footer {
    background: rgba(6, 9, 7, 0.85);
    backdrop-filter: blur(10px);
}

/* Smooth reveal adjustments */
.reveal { 
    opacity: 0; 
    transform: translateY(40px) scale(0.98); 
    filter: blur(5px);
    transition: opacity 0.8s cubic-bezier(0.2, 0.8, 0.2, 1), transform 0.8s cubic-bezier(0.2, 0.8, 0.2, 1), filter 0.8s ease !important; 
}
.reveal.visible { 
    opacity: 1; 
    transform: translateY(0) scale(1); 
    filter: blur(0);
}
"""

css += dark_theme_css

with open('/home/user/server-site/styles.css', 'w') as f:
    f.write(css)

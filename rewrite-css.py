import re

with open('/home/user/server-site/styles.css', 'r') as f:
    css = f.read()

# I will append the brand new premium styles at the end, using !important to override previous styles.

premium_css = """
/* =========================================================
   ULTIMATE PREMIUM DARK THEME (E-SPORTS / STORE STYLE)
========================================================= */

/* Dark Backgrounds Everywhere */
body { background: #0a0a0a !important; color: #a1a1aa !important; }
.site-bg { background: #0a0a0a !important; }
.bg-one { 
    background-image: url('assets/namaste-bg.jpg') !important;
    opacity: 0.15 !important; 
    filter: brightness(0.4) saturate(1.2) contrast(1.2) !important; 
    mix-blend-mode: normal !important;
    animation: bgFloat 60s ease-in-out infinite alternate !important;
}
.bg-two, .bg-three { display: none !important; }
.bg-vignette { 
    background: linear-gradient(180deg, rgba(10,10,10,0.2) 0%, rgba(10,10,10,0.8) 50%, #0a0a0a 100%) !important; 
}
.voxel-grid { opacity: 0.03 !important; }

/* Global Text Colors */
.minecraft-title, h1, h2, h3, h4, .glowing-title, .hero-side h3, .glass-card h3, .rule-card h3, .donation-info-card h2, .donation-qr-card h2, .donation-method-card h2, .vote-heading-clean h2, .store-welcome-panel h2 {
    color: #f3f4f6 !important;
    text-shadow: none !important;
    font-weight: 900 !important;
    text-transform: uppercase;
}
.muted { color: #9ca3af !important; }

/* Page Hero */
.page-hero, .staff-hero-clean, .support-hero-pro, .donation-hero, .store-hero {
    background: transparent !important;
    border-bottom: 1px solid rgba(255,255,255,0.05);
}

/* Base Cards (No more blur, solid dark flat UI) */
.glass-card, .staff-card, .donation-method-card, .donation-info-card, .donation-qr-card, .rule-card, .vote-detail-card, .announcement, .support-category-card, .cart-sticky, .login-box, .payment-box, .join-panel-pro, .social-panel-pro, .event-card, .reward-card, .event-banner {
    background: #111111 !important;
    backdrop-filter: none !important;
    -webkit-backdrop-filter: none !important;
    border: 1px solid #1f1f1f !important;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5) !important;
    border-radius: 12px !important;
    color: #a1a1aa !important;
    transition: transform 0.3s ease, border-color 0.3s ease;
}
.glass-card:hover, .staff-card:hover, .rule-card:hover {
    border-color: #ef4444 !important;
    transform: translateY(-4px) !important;
}

/* Store Layout Redesign */
.professional-store {
    display: grid !important;
    grid-template-columns: 260px 1fr 320px !important;
    gap: 24px !important;
    align-items: start !important;
    max-width: 1400px;
    margin: 0 auto;
}

/* Left Sidebar (Categories) */
.store-sidebar {
    background: #111111 !important;
    border: 1px solid #1f1f1f !important;
    border-radius: 12px;
    padding: 20px 0;
    position: sticky;
    top: 100px;
}
.store-sidebar h3 {
    font-size: 14px !important;
    color: #ef4444 !important;
    margin: 0 20px 16px;
    letter-spacing: 1px;
}
.vertical-tabs {
    display: flex;
    flex-direction: column;
    gap: 4px;
}
.vertical-tabs button {
    background: transparent !important;
    color: #a1a1aa !important;
    border: none !important;
    text-align: left;
    padding: 14px 20px !important;
    font-size: 15px !important;
    font-weight: 800 !important;
    cursor: pointer;
    border-left: 3px solid transparent !important;
    transition: all 0.2s ease !important;
    border-radius: 0 !important;
    box-shadow: none !important;
    display: flex;
    align-items: center;
    gap: 12px;
}
.vertical-tabs button:hover {
    color: #f3f4f6 !important;
    background: rgba(255,255,255,0.03) !important;
}
.vertical-tabs button.active {
    color: #f3f4f6 !important;
    background: linear-gradient(90deg, rgba(239, 68, 68, 0.1), transparent) !important;
    border-left: 3px solid #ef4444 !important;
}

/* Main Content */
.store-main-content {
    display: flex;
    flex-direction: column;
    gap: 24px;
}
.store-welcome-panel {
    background: #111111 !important;
    border: 1px solid #1f1f1f !important;
    border-radius: 12px;
    padding: 30px;
}
.welcome-sub {
    font-size: 12px;
    color: #9ca3af;
    letter-spacing: 1px;
    margin-bottom: 4px;
}
.welcome-title {
    font-size: 32px !important;
    color: #ef4444 !important;
    margin-bottom: 12px !important;
}
.welcome-desc {
    font-size: 14px;
    line-height: 1.6;
    color: #a1a1aa;
}

.global-store-head {
    border-bottom: 1px solid #1f1f1f;
    padding-bottom: 12px;
    margin-top: 10px;
}
.global-store-head h2 {
    font-size: 20px !important;
    color: #f3f4f6 !important;
    margin-bottom: 4px;
}
.global-store-head p {
    font-size: 11px;
    color: #6b7280;
    letter-spacing: 0.5px;
    text-transform: uppercase;
}

/* Store Products */
.shop-grid {
    display: grid !important;
    grid-template-columns: repeat(3, 1fr) !important;
    gap: 20px !important;
}
.store-product {
    background: #111111 !important;
    border: 1px solid #1f1f1f !important;
    border-radius: 12px !important;
    padding: 24px 20px !important;
    position: relative;
    display: flex !important;
    flex-direction: column !important;
    align-items: center !important;
    text-align: center !important;
    transition: transform 0.3s ease, border-color 0.3s ease !important;
}
.store-product:hover {
    border-color: #ef4444 !important;
    transform: translateY(-4px) !important;
}
.store-product::before { display: none !important; }

.product-tag {
    position: absolute;
    top: -1px;
    right: 20px;
    padding: 4px 10px;
    font-size: 10px;
    font-weight: 900;
    color: #fff;
    border-radius: 0 0 4px 4px;
    letter-spacing: 1px;
}
.product-tag.common { background: #ef4444; }
.product-tag.rare { background: #f59e0b; }
.product-tag.epic { background: #8b5cf6; }
.product-tag.mythic { background: #3b82f6; }

.store-product .product-img {
    width: 80px !important;
    height: 80px !important;
    margin: 20px 0 16px !important;
    filter: drop-shadow(0 10px 15px rgba(0,0,0,0.5)) !important;
    animation: floatStoreItem 4s ease-in-out infinite;
}
.store-product h3 {
    font-size: 18px !important;
    margin-bottom: 8px !important;
    color: #f3f4f6 !important;
}
.product-price {
    color: #ef4444 !important;
    font-weight: 900 !important;
    font-size: 16px !important;
    margin-bottom: 20px !important;
}

.product-actions {
    display: flex;
    width: 100%;
    gap: 8px;
    margin-top: auto;
}
.product-actions .glow-btn {
    flex: 1;
    background: linear-gradient(135deg, #ef4444, #b91c1c) !important;
    box-shadow: none !important;
    border-radius: 6px !important;
    padding: 10px !important;
    font-size: 13px !important;
    letter-spacing: 1px !important;
}
.product-actions .glow-btn:hover {
    background: linear-gradient(135deg, #f87171, #dc2626) !important;
}
.product-actions .info-btn {
    width: 38px;
    height: 38px;
    border-radius: 6px;
    background: #1f1f1f;
    color: #a1a1aa;
    border: 1px solid #2a2a2a;
    font-weight: 900;
    cursor: pointer;
    transition: all 0.2s;
    flex-shrink: 0;
}
.product-actions .info-btn:hover {
    background: #2a2a2a;
    color: #fff;
}

/* Cart Panel Update */
.cart-sticky {
    background: #111111 !important;
    border: 1px solid #1f1f1f !important;
    border-radius: 12px !important;
    padding: 24px !important;
    box-shadow: none !important;
}
.cart-row {
    background: #1a1a1a !important;
    border: 1px solid #2a2a2a !important;
}
.checkout-btn {
    background: linear-gradient(135deg, #ef4444, #b91c1c) !important;
    box-shadow: none !important;
    border-radius: 6px !important;
}

/* Change Buttons globally */
.glow-btn {
    background: linear-gradient(135deg, #ef4444, #b91c1c) !important;
    box-shadow: none !important;
    border-radius: 6px !important;
    color: #fff !important;
}
.glow-btn:hover {
    background: linear-gradient(135deg, #f87171, #dc2626) !important;
    box-shadow: 0 4px 15px rgba(239, 68, 68, 0.4) !important;
    transform: translateY(-2px) !important;
}

/* General Navbar Updates */
.navbar {
    background: #0a0a0a !important;
    border-bottom: 1px solid #1f1f1f !important;
    box-shadow: 0 4px 20px rgba(0,0,0,0.5) !important;
}

/* Make sure active state in JS uses flex for vertical tabs */
@media (max-width: 1100px) {
    .professional-store {
        grid-template-columns: 1fr !important;
    }
    .store-sidebar {
        position: relative;
        top: 0;
    }
    .vertical-tabs {
        flex-direction: row;
        flex-wrap: wrap;
    }
    .vertical-tabs button {
        border-left: none !important;
        border-bottom: 3px solid transparent !important;
    }
    .vertical-tabs button.active {
        border-left: none !important;
        border-bottom: 3px solid #ef4444 !important;
        background: linear-gradient(0deg, rgba(239, 68, 68, 0.1), transparent) !important;
    }
}
@media (max-width: 760px) {
    .shop-grid {
        grid-template-columns: repeat(2, 1fr) !important;
    }
}
@media (max-width: 500px) {
    .shop-grid {
        grid-template-columns: 1fr !important;
    }
}
"""

css += premium_css

with open('/home/user/server-site/styles.css', 'w') as f:
    f.write(css)

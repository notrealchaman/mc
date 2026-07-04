import re

with open('/home/user/server-site/styles.css', 'r') as f:
    css = f.read()

# Restore glassmorphism to the dark theme cards
css = re.sub(
    r'\/\* Base Cards \(No more blur, solid dark flat UI\) \*\/.*?(?=\/\* Store Layout Redesign \*\/)',
    r'''/* Premium Dark Glassmorphism Cards */
.glass-card, .staff-card, .donation-method-card, .donation-info-card, .donation-qr-card, .rule-card, .vote-detail-card, .announcement, .support-category-card, .cart-sticky, .login-box, .payment-box, .join-panel-pro, .social-panel-pro, .event-card, .reward-card, .event-banner, .store-sidebar, .store-welcome-panel {
    background: rgba(12, 12, 14, 0.65) !important;
    backdrop-filter: blur(16px) !important;
    -webkit-backdrop-filter: blur(16px) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5) !important;
    border-radius: 12px !important;
    color: #a1a1aa !important;
    transition: transform 0.3s ease, border-color 0.3s ease !important;
}
.glass-card:hover, .staff-card:hover, .rule-card:hover {
    border-color: rgba(239, 68, 68, 0.6) !important;
    transform: translateY(-4px) !important;
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.7), 0 0 20px rgba(239, 68, 68, 0.1) !important;
}
''', css, flags=re.DOTALL
)

# And fix the store product background to also be glass
css = re.sub(
    r'\.store-product \{\s*background: #111111 !important;',
    r'.store-product {\n    background: rgba(12, 12, 14, 0.65) !important;\n    backdrop-filter: blur(16px) !important;\n    -webkit-backdrop-filter: blur(16px) !important;',
    css
)

with open('/home/user/server-site/styles.css', 'w') as f:
    f.write(css)

import re

with open('/home/user/server-site/index.html', 'r') as f:
    html = f.read()

# Replace Footer Text & Add Logo
old_footer_col = r'<div class="footer-col">\s*<p>Clean no-claim Minecraft survival community.</p>\s*</div>'
new_footer_col = """<div class="footer-col">
        <img src="assets/namaste-logo-clean.png" alt="NamasteMC Logo" style="width: 160px; margin-bottom: 12px; filter: drop-shadow(0 4px 10px rgba(0,0,0,0.4));">
        <p>The ultimate no-claim survival experience. Build your legacy, raid the competition, and survive the wild.</p>
      </div>"""
html = re.sub(old_footer_col, new_footer_col, html)

with open('/home/user/server-site/index.html', 'w') as f:
    f.write(html)


with open('/home/user/server-site/styles.css', 'r') as f:
    css = f.read()

# Remove store sidebar background & border
css += """
/* Store Sidebar transparency */
.store-sidebar {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}

/* Footer transparency and no border */
.site-footer {
    background: transparent !important;
    border-top: none !important;
    backdrop-filter: none !important;
    -webkit-backdrop-filter: none !important;
}
.footer-legal {
    border-top: 1px solid rgba(250, 214, 100, 0.1) !important;
}

/* Staff Panel / Card transparency (remove light background) */
.pro-staff-card, .staff-application-panel, .staff-card {
    background: rgba(18, 28, 14, 0.3) !important;
    border: 1px solid rgba(250, 214, 100, 0.1) !important;
    box-shadow: none !important;
}
.pro-staff-card::after {
    display: none !important; /* remove light gradient overlay if any */
}
"""

with open('/home/user/server-site/styles.css', 'w') as f:
    f.write(css)


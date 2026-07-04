with open('/home/user/server-site/styles.css', 'r') as f:
    css = f.read()
css += """
.site-footer, .footer-legal, .footer-main {
    border: none !important;
    border-top: none !important;
    border-bottom: none !important;
    box-shadow: none !important;
}
"""
with open('/home/user/server-site/styles.css', 'w') as f:
    f.write(css)

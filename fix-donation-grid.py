with open('/home/user/server-site/styles.css', 'r') as f:
    css = f.read()

css += """
.donation-showcase {
    grid-template-columns: repeat(2, 1fr) !important;
}
.donation-info-card, .donation-qr-card, .donation-method-card, .join-staff-card {
    height: 100%;
}
"""

with open('/home/user/server-site/styles.css', 'w') as f:
    f.write(css)

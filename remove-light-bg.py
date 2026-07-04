with open('/home/user/server-site/styles.css', 'r') as f:
    css = f.read()

# Add a block to remove borders, bottom margins, and light backgrounds explicitly
css += """

/* Ensure no light backgrounds on staff heroes or page heroes */
.page-hero, .staff-hero-clean, .support-hero-pro, .donation-hero, .store-hero {
    background: transparent !important;
    border-bottom: none !important;
}

/* Remove huge gap down of website */
.content-section {
    padding-bottom: 20px !important;
}
.site-footer {
    margin-top: 0px !important;
    padding-top: 40px !important;
}

/* Make sure footer has no bottom border */
.footer-legal, .footer-main {
    border: none !important;
}
"""

with open('/home/user/server-site/styles.css', 'w') as f:
    f.write(css)

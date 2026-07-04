with open('/home/user/server-site/styles.css', 'r') as f:
    css = f.read()

css += """
/* Fix Bottom Gap completely */
html, body {
    margin: 0 !important;
    padding: 0 !important;
}
.site-footer {
    margin-bottom: 0 !important;
    padding-bottom: 30px !important;
}
.content-section {
    margin-bottom: 0 !important;
}
"""

with open('/home/user/server-site/styles.css', 'w') as f:
    f.write(css)

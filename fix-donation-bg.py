with open('/home/user/server-site/styles.css', 'r') as f:
    css = f.read()

css = css.replace(""".donation-form, .donation-form-wide {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    backdrop-filter: none !important;
    -webkit-backdrop-filter: none !important;
}""", """/* Removed completely transparent form so it uses the glass vibe */""")

with open('/home/user/server-site/styles.css', 'w') as f:
    f.write(css)

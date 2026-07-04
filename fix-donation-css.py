with open('/home/user/server-site/styles.css', 'r') as f:
    css = f.read()

# Fix grid layout back to 3 columns
css = css.replace('.donation-showcase {', '.donation-showcase-override {')
css += """
.donation-showcase {
    grid-template-columns: 1.15fr 0.9fr 1.05fr !important;
}

@media (max-width:1100px){
    .donation-showcase {
        grid-template-columns: 1fr !important;
    }
}
"""

with open('/home/user/server-site/styles.css', 'w') as f:
    f.write(css)

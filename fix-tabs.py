with open('/home/user/server-site/styles.css', 'r') as f:
    css = f.read()

css += """
/* Shop tabs background removal */
.shop-tabs, .vertical-tabs {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    backdrop-filter: none !important;
    -webkit-backdrop-filter: none !important;
    padding: 0 !important;
}

/* Ensure staff apply panel also has transparent vibe background */
.staff-application-panel {
    background: rgba(18, 28, 14, 0.4) !important;
    border: 1px solid rgba(250, 214, 100, 0.15) !important;
    backdrop-filter: blur(16px) !important;
}

/* Also ensure no random backgrounds anywhere */
.store-summary {
    background: rgba(18, 28, 14, 0.4) !important;
    border: 1px solid rgba(250, 214, 100, 0.15) !important;
}
"""

with open('/home/user/server-site/styles.css', 'w') as f:
    f.write(css)

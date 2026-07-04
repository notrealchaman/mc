with open('/home/user/server-site/styles.css', 'r') as f:
    css = f.read()

css += """
/* Fix ALL Staff panels and cards */
.pro-staff-card, .staff-application-panel, .staff-card, .join-staff-card, .staff-section-pro {
    background: rgba(18, 28, 14, 0.3) !important;
    border: 1px solid rgba(250, 214, 100, 0.15) !important;
    box-shadow: none !important;
    backdrop-filter: blur(16px) !important;
    -webkit-backdrop-filter: blur(16px) !important;
}
.join-staff-card {
    background: rgba(18, 28, 14, 0.4) !important;
    border: 1px dashed rgba(250, 214, 100, 0.4) !important;
}
.question-mark {
    background: rgba(250, 214, 100, 0.1) !important;
    color: #facc15 !important;
    border: 2px dashed rgba(250, 214, 100, 0.4) !important;
    box-shadow: none !important;
}
.role-pill {
    background: rgba(250, 214, 100, 0.1) !important;
    border: 1px solid rgba(250, 214, 100, 0.2) !important;
    color: #facc15 !important;
}
"""

with open('/home/user/server-site/styles.css', 'w') as f:
    f.write(css)

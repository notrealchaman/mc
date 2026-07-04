import re

with open('/home/user/server-site/styles.css', 'r') as f:
    css = f.read()

# Enhance Glow Buttons
css = re.sub(
    r'\.glow-btn \{.*?\}',
    r'''
.glow-btn {
    background: linear-gradient(135deg, #10b981, #06b6d4) !important;
    color: #ffffff !important;
    border: none !important;
    box-shadow: 0 4px 15px rgba(16, 185, 129, 0.4), inset 0 -3px 0 rgba(0,0,0,0.2) !important;
    font-weight: 900 !important;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    border-radius: 14px;
    transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
}
.glow-btn:hover {
    background: linear-gradient(135deg, #34d399, #22d3ee) !important;
    box-shadow: 0 8px 25px rgba(16, 185, 129, 0.6), inset 0 -3px 0 rgba(0,0,0,0.1) !important;
    transform: translateY(-3px);
}
''', css, flags=re.DOTALL
)

# Enhance Login/Logout Colors
css = re.sub(
    r'/\* Improved Login / Logout Button Colors \*/.*?/\* Other Tweaks for Dark Theme \*/',
    r'''/* Improved Login / Logout Button Colors */
.nav-cta.login-toggle {
    background: linear-gradient(135deg, rgba(255,255,255,0.05), rgba(255,255,255,0.01)) !important;
    border: 1px solid rgba(255, 255, 255, 0.15) !important;
    color: #ffffff !important;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2) !important;
    border-radius: 999px !important;
    padding: 12px 24px !important;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
}
.nav-cta.login-toggle:hover {
    background: linear-gradient(135deg, rgba(32, 199, 107, 0.2), rgba(32, 199, 107, 0.05)) !important;
    border-color: rgba(32, 199, 107, 0.5) !important;
    box-shadow: 0 8px 25px rgba(32, 199, 107, 0.3) !important;
    transform: translateY(-2px);
}
.nav-cta.login-toggle.logged-in {
    background: linear-gradient(135deg, rgba(239, 68, 68, 0.15), rgba(239, 68, 68, 0.05)) !important;
    border-color: rgba(239, 68, 68, 0.5) !important;
    color: #fca5a5 !important;
    box-shadow: 0 4px 15px rgba(239, 68, 68, 0.2) !important;
}
.nav-cta.login-toggle.logged-in::before {
    background: #ef4444 !important;
    box-shadow: 0 0 10px rgba(239, 68, 68, 0.8) !important;
}
.nav-cta.login-toggle.logged-in:hover {
    background: linear-gradient(135deg, rgba(239, 68, 68, 0.25), rgba(239, 68, 68, 0.1)) !important;
    box-shadow: 0 8px 25px rgba(239, 68, 68, 0.4) !important;
}

/* Other Tweaks for Dark Theme */''', css, flags=re.DOTALL
)

with open('/home/user/server-site/styles.css', 'w') as f:
    f.write(css)

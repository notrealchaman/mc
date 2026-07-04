import re

with open('/home/user/server-site/index.html', 'r') as f:
    html = f.read()

# Make sure the toggle button is in the right place next to the login button.
# Previously the regex might have put it in a weird spot if `<button class="nav-cta login-toggle"` was somewhere else.
html = re.sub(
    r'<button id="themeToggle".*?</button>\s*<button class="nav-cta login-toggle"[^>]*>Login</button>',
    r'''<div class="nav-actions" style="display:flex; align-items:center;">
      <button id="themeToggle" class="theme-toggle" title="Toggle Theme">☀️</button>
      <button class="nav-cta login-toggle" id="loginToggle" type="button">Login</button>
    </div>''',
    html, flags=re.DOTALL
)

with open('/home/user/server-site/index.html', 'w') as f:
    f.write(html)

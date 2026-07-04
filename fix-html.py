import re

with open('/home/user/server-site/index.html', 'r') as f:
    html = f.read()

# 1. Remove the Theme Toggle Switch
html = re.sub(r'<button id="themeToggle"[^>]*>.*?</button>', '', html, flags=re.DOTALL)

# 2. Remove the "WELCOME TO THE OFFICIAL..." store panel
html = re.sub(r'<div class="store-welcome-panel reveal">.*?</div>', '', html, flags=re.DOTALL)

# 3. Completely replace the footer with the exact required text
new_footer = """
  <footer class="site-footer reveal">
    <div class="footer-main">
      <div class="footer-col">
        <p>Clean no-claim Minecraft survival community.</p>
      </div>
      <div class="footer-col">
        <h4>Server</h4>
        <p><a href="javascript:void(0)" id="copyFooterIp">play.namaste.fun</a></p>
        <p>Java + Bedrock</p>
      </div>
      <div class="footer-col">
        <h4>Community</h4>
        <p><a href="https://discord.gg/AdCEfFkCKe" target="_blank" rel="noreferrer">Discord</a></p>
        <p><a href="https://www.instagram.com/namaste_mc11?utm_source=qr&igsh=MTd1cWZrcjB2bzdrZw==" target="_blank" rel="noreferrer">Instagram</a></p>
        <p>Vote &bull; Store &bull; Support</p>
      </div>
    </div>
    <div class="footer-legal">
      <p>Copyright © NAMASTE MC 2026. All Rights Reserved.</p>
      <p>We are not affiliated with Mojang AB.</p>
      <p>Made by MR.SINGH</p>
    </div>
  </footer>
"""
html = re.sub(r'<footer.*?</footer>', new_footer.strip(), html, flags=re.DOTALL)

with open('/home/user/server-site/index.html', 'w') as f:
    f.write(html)

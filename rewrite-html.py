import re

with open('/home/user/server-site/index.html', 'r') as f:
    html = f.read()

# We want to replace the old shop-tabs with a new sidebar
old_tabs = r'<div class="shop-tabs reveal" id="shopTabs">.*?</div>'
new_sidebar = """
          <aside class="store-sidebar reveal">
            <h3>≡ SELECT A CATEGORY</h3>
            <div class="shop-tabs vertical-tabs" id="shopTabs">
              <button class="active" data-filter="all"><span class="tab-icon">✨</span> All Packages</button>
              <button data-filter="Rank"><span class="tab-icon">👑</span> Ranks</button>
              <button data-filter="Shard Booster"><span class="tab-icon">⚡</span> Coin Shop</button>
              <button data-filter="Crate Key"><span class="tab-icon">🔑</span> Crate Keys</button>
              <button data-filter="Coins"><span class="tab-icon">💰</span> Support</button>
            </div>
          </aside>
"""

# Actually, the user's screenshot has: "Ranks", "Coin Shop", "Crate Keys", "Support".
# We have Ranks, Boosters, Crate Keys, Coins. I'll map them appropriately.

html = re.sub(old_tabs, '', html, flags=re.DOTALL)

# Now inject the sidebar and the welcome panel into store-main
welcome_panel = """
          <aside class="store-sidebar reveal">
            <h3>≡ SELECT A CATEGORY</h3>
            <div class="shop-tabs vertical-tabs" id="shopTabs">
              <button class="active" data-filter="all"><span class="tab-icon">✨</span> All Packages</button>
              <button data-filter="Rank"><span class="tab-icon">👑</span> Ranks</button>
              <button data-filter="Shard Booster"><span class="tab-icon">⚡</span> Boosters</button>
              <button data-filter="Crate Key"><span class="tab-icon">🔑</span> Crate Keys</button>
              <button data-filter="Coins"><span class="tab-icon">💰</span> Coins</button>
            </div>
          </aside>
          
          <div class="store-main-content">
            <div class="store-welcome-panel reveal">
              <p class="welcome-sub">WELCOME TO THE OFFICIAL</p>
              <h2 class="welcome-title">NAMASTE MC STORE</h2>
              <p class="welcome-desc">Please allow up to 15 minutes for a purchased package to appear in-game. Purchases made with eSewa or UPI require uploading a screenshot for manual admin verification. Contact an admin or join our Discord if you have any issues.</p>
            </div>
            
            <div class="store-category-head global-store-head reveal">
              <h2 id="currentCategoryTitle">AVAILABLE PACKAGES</h2>
              <p>TAP INFO TO SEE PERKS & KIT, OR <b>ADD</b> TO PUT IN CART.</p>
            </div>
"""

html = re.sub(r'<div class="store-main">.*?<div class="store-summary reveal">.*?</div>', welcome_panel, html, flags=re.DOTALL)

# We need to close the `<div class="store-main-content">` right before `<aside class="cart-panel`
html = re.sub(r'(<aside class="cart-panel)', r'</div>\n        \1', html)

with open('/home/user/server-site/index.html', 'w') as f:
    f.write(html)

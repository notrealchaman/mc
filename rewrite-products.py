import re

with open('/home/user/server-site/index.html', 'r') as f:
    html = f.read()

def replacer(match):
    full = match.group(0)
    category = match.group(1)
    img = match.group(2)
    price = match.group(3)
    title = match.group(4)
    btn_attrs = match.group(5)
    
    # We add a fake rarity tag just for the premium look (we'll just use the category name or something cool)
    tag = "PREMIUM"
    if "VIP" in title or "1x" in title or "Rakta Key" in title or "500" in title: tag = "COMMON"
    elif "Rakta" in title or "3x" in title or "Himali" in title or "1,000" in title: tag = "RARE"
    elif "Legend" in title or "5x" in title or "Amethyst" in title or "2,500" in title: tag = "EPIC"
    elif "Rolex" in title or "10x" in title or "Namaste Key" in title or "5,000" in title: tag = "MYTHIC"
    
    return f'''<article class="product-card store-product" data-category="{category}">
                <span class="product-tag {tag.lower()}">{tag}</span>
                {img}
                <h3>{title}</h3>
                <div class="product-price">{price}</div>
                <div class="product-actions">
                  <button class="glow-btn small add-cart" {btn_attrs}>+ ADD</button>
                  <button class="info-btn" title="View details">i</button>
                </div>
              </article>'''

# Regex to capture the parts of the old product card
# Old format: <article class="product-card store-product" data-category="Rank"><img class="product-img" src="..." alt="..."><div class="product-top"><strong>Rs. 100</strong></div><h3>VIP</h3><p>...</p><button class="glow-btn small add-cart" data-name="VIP Rank" data-price="100" data-category="Rank">Add</button></article>

html = re.sub(
    r'<article class="product-card store-product(?: featured-product)?" data-category="([^"]+)">\s*(<img class="product-img"[^>]+>)\s*<div class="product-top"><strong>([^<]+)</strong></div>\s*<h3>([^<]+)</h3>\s*<p>[^<]+</p>\s*<button class="glow-btn small add-cart" ([^>]+)>Add</button>\s*</article>',
    replacer, html
)

# Also remove the old `<div class="store-category-head"><h2>...</h2><span>...</span></div>` since we have a global one now
html = re.sub(r'<div class="store-category-head"><h2>[^<]+</h2><span>[^<]+</span></div>', '', html)

with open('/home/user/server-site/index.html', 'w') as f:
    f.write(html)

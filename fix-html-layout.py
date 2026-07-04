import re

with open('/home/user/server-site/index.html', 'r') as f:
    html = f.read()

# Let's fix the extra </div> before aside and the layout.
# Currently we have `<div class="store-main-content">` which contains the categories? No, the categories are outside `store-main-content`.
# Let's completely extract the whole `store-layout` section and reconstruct it safely.

store_match = re.search(r'<section class="content-section store-layout professional-store">(.*?)</section>', html, re.DOTALL)
if store_match:
    store_html = store_match.group(1)
    
    # We want:
    # <aside store-sidebar>
    # <div store-main-content>
    #   <welcome panel>
    #   <global head>
    #   <categories...>
    # </div>
    # <aside cart>
    
    # Extract sidebar
    sidebar_match = re.search(r'<aside class="store-sidebar reveal">.*?</aside>', store_html, re.DOTALL)
    sidebar = sidebar_match.group(0) if sidebar_match else ""
    
    # Extract welcome panel and global head
    welcome_match = re.search(r'<div class="store-welcome-panel reveal">.*?</div>\s*<div class="store-category-head global-store-head reveal">.*?</div>', store_html, re.DOTALL)
    welcome = welcome_match.group(0) if welcome_match else ""
    
    # Extract categories
    categories = re.findall(r'<div class="store-category reveal" data-shop-category="[^"]+">.*?</div>\s*</div>', store_html, re.DOTALL)
    # Actually, a better way to extract categories is just finding all `<div class="store-category reveal"` blocks
    # Wait, the regex `.*?</div>\s*</div>` is brittle. Let's just find them by splitting or regex.
    categories_str = ""
    cats = re.findall(r'(<div class="store-category reveal" data-shop-category="[^"]+">.*?</article>\s*</div>\s*</div>)', store_html, re.DOTALL)
    if not cats:
        # Fallback regex
        cats = re.findall(r'(<div class="store-category reveal" data-shop-category="[^"]+">.*?</div>\s*</div>)', store_html, re.DOTALL)
    categories_str = "\n".join(cats)
    
    # Extract cart
    cart_match = re.search(r'<aside class="cart-panel reveal delay-1">.*?</aside>', store_html, re.DOTALL)
    cart = cart_match.group(0) if cart_match else ""

    new_store_html = f"""
        {sidebar}
        <div class="store-main-content">
            {welcome}
            {categories_str}
        </div>
        {cart}
    """
    
    html = html[:store_match.start(1)] + new_store_html + html[store_match.end(1):]

with open('/home/user/server-site/index.html', 'w') as f:
    f.write(html)

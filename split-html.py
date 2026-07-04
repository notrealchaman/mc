import re

with open('/home/user/server-site/index.html', 'r') as f:
    html = f.read()

# Separate the layout into top (up to <main id="app">) and bottom (from <footer> to the end)
# Oh wait, we need to extract sections safely.
# A regex to capture each section: <section class="page(?: active)?" id="([^"]+)".*?(?=</section>\s*<!--|$|</main>)
# Actually, it's safer to split using a known pattern.
# They are all <section class="page" id="xxx" data-page-panel="xxx">...</section>

sections = []
pattern = r'(<section class="page[^"]*" id="([^"]+)".*?</section>)'
matches = re.finditer(pattern, html, flags=re.DOTALL)

for match in matches:
    section_html = match.group(1)
    section_id = match.group(2)
    # Ensure it's active
    section_html = section_html.replace('class="page"', 'class="page active"')
    sections.append((section_id, section_html))

# We need the prefix and suffix of the document
# Prefix is everything before the first section
prefix_match = re.search(r'^(.*?)<section class="page', html, flags=re.DOTALL)
prefix = prefix_match.group(1)

# Suffix is everything after the last section
suffix_match = re.search(r'.*</section>\s*(</main>.*)$', html, flags=re.DOTALL)
suffix = suffix_match.group(1)

# We need to update the links in the prefix to point to the correct files
nav_links = {
    'home': 'index.html',
    'rules': 'rules.html',
    'staff': 'staff.html',
    'vote': 'vote.html',
    'store': 'store.html',
    'donation': 'donation.html',
    'support': 'support.html'
}

for page_id, section_html in sections:
    filename = 'index.html' if page_id == 'home' else f'{page_id}.html'
    
    # Update prefix links for THIS specific page
    page_prefix = prefix
    
    for link_id, link_file in nav_links.items():
        # Replace href="#id" with href="id.html"
        page_prefix = re.sub(rf'href="#{link_id}"', f'href="{link_file}"', page_prefix)
    
    # We need to set the "active" class on the correct nav-link
    # Remove active class from all
    page_prefix = re.sub(r'class="nav-link active"', 'class="nav-link"', page_prefix)
    # Add active class to the current page
    page_prefix = re.sub(rf'href="{nav_links[page_id]}" class="nav-link"', f'href="{nav_links[page_id]}" class="nav-link active"', page_prefix)
    
    # Save the file
    with open(f'/home/user/server-site/{filename}', 'w') as f:
        f.write(page_prefix + section_html + '\n  ' + suffix)

print("Split completed.")

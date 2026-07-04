import re

with open('/home/user/server-site/script.js', 'r') as f:
    js = f.read()

# Update the tab listener to change the title
new_listener = """
shopTabs?.addEventListener('click', e => {
  const btn = e.target.closest('button[data-filter]');
  if(!btn) return;
  shopTabs.querySelectorAll('button').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  const filter = btn.dataset.filter;
  
  const catTitle = document.getElementById('currentCategoryTitle');
  if(catTitle) {
      if(filter === 'all') catTitle.innerText = "AVAILABLE PACKAGES";
      else if(filter === 'Rank') catTitle.innerText = "AVAILABLE RANKS";
      else if(filter === 'Shard Booster') catTitle.innerText = "AVAILABLE BOOSTERS";
      else if(filter === 'Crate Key') catTitle.innerText = "AVAILABLE CRATE KEYS";
      else if(filter === 'Coins') catTitle.innerText = "AVAILABLE COINS";
  }

  document.querySelectorAll('[data-shop-category]').forEach(section => {
    section.style.display = (filter === 'all' || section.dataset.shopCategory === filter) ? '' : 'none';
  });
});
"""

js = re.sub(
    r'shopTabs\?\.addEventListener\(\'click\', e => \{.*?section\.style\.display = .*?\}\);\n\}\);',
    new_listener.strip(),
    js, flags=re.DOTALL
)

with open('/home/user/server-site/script.js', 'w') as f:
    f.write(js)

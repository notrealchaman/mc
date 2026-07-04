with open('/home/user/server-site/script.js', 'a') as f:
    f.write("\n")
    f.write("document.getElementById('copyFooterIp')?.addEventListener('click', () => { document.getElementById('copyIp')?.click(); });\n")

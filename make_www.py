import os, re, shutil
os.makedirs("www/hz", exist_ok=True)
for f in ("index.html", "course.json", "icon.png"):
    shutil.copy(f, "www/" + f)
shutil.copy("node_modules/hanzi-writer/dist/hanzi-writer.min.js", "www/hanzi-writer.min.js")
txt = open("course.json", encoding="utf-8").read()
chars = sorted(set(re.findall(r"[\u4e00-\u9fff]", txt)))
n = 0
for c in chars:
    p = "node_modules/hanzi-writer-data/%s.json" % c
    if os.path.exists(p):
        shutil.copy(p, "www/hz/%x.json" % ord(c)); n += 1
print(len(chars), "caracteres,", n, "com dados de traços")

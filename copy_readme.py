import os, sys
src_path = "readme_new.md"
dst_path = ".agents/README.md"
with open(src_path, "r", encoding="utf-8") as f:
    content = f.read()
with open(dst_path + ".pybak", "w", encoding="utf-8") as f:
    f.write(content)

import os
import re

wiki_root = "/Users/marius/Github/easyVerwaltungHardware.wiki"

def find_md_files(root):
    md_files = []
    for dirpath, _, filenames in os.walk(root):
        for f in filenames:
            if f.endswith(".md"):
                md_files.append(os.path.join(dirpath, f))
    return md_files

def extract_links(file_path):
    links = []
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
        matches = re.findall(r'\[([^\]]+)\]\(([^)]+)\)', content)
        for text, target in matches:
            links.append((text, target))
    return links

def get_suggested_path(source_file, target):
    target_clean = target.split('#')[0]
    if not target_clean:
        return None
    
    # Try common extensions if missing
    if not target_clean.endswith(".md"):
        # This is a bit simplistic, but we can search for the file
        target_name = os.path.basename(target_clean)
        for root, dirs, files in os.walk(wiki_root):
            if target_name + ".md" in files:
                return os.path.relpath(os.path.join(root, target_name + ".md"), os.path.dirname(source_file))
            if target_name in files:
                return os.path.relpath(os.path.join(root, target_name), os.path.dirname(source_file))
    return "Not Found"

def check_link(source_file, target):
    if target.startswith(("http://", "https://", "mailto:", "tel:")):
        return True, None
    if target.startswith("#"):
        return True, None
    
    target_clean = target.split('#')[0]
    if not target_clean:
        return True, None
        
    source_dir = os.path.dirname(source_file)
    
    possible_paths = [
        os.path.join(source_dir, target_clean),
        os.path.join(source_dir, target_clean + ".md"),
        os.path.join(wiki_root, target_clean),
        os.path.join(wiki_root, target_clean + ".md"),
    ]
    
    # Handle weird characters like the dash in Onboarding-‐-Entwicklungsstart
    # The dash in the filename is U+2010 (HYPHEN), not U+002D (HYPHEN-MINUS)
    # Let's try to normalize or just check if it exists
    
    for p in possible_paths:
        if os.path.isfile(p):
            return True, p
            
    return False, None

md_files = find_md_files(wiki_root)
all_results = []

for md_file in md_files:
    links = extract_links(md_file)
    rel_source = os.path.relpath(md_file, wiki_root)
    for text, target in links:
        is_ok, found_path = check_link(md_file, target)
        if not is_ok:
            suggestion = get_suggested_path(md_file, target)
            all_results.append({
                "source": rel_source,
                "target": target,
                "status": "Broken",
                "suggestion": suggestion
            })

print(f"{'Source File':<30} | {'Link Target':<40} | {'Status':<7} | {'Suggested'}")
print("-" * 110)
for res in all_results:
    print(f"{res['source']:<30} | {res['target']:<40} | {res['status']:<7} | {res['suggestion']}")

# print("\n--- Broken Links in Home.md ---")
home_broken = [r for r in all_results if r['source'] == "Home.md"]
if home_broken:
    for r in home_broken:
        print(f"Target: {r['target']} -> Suggested: {r['suggestion']}")
else:
    print("None found.")

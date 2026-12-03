
import glob

ls = []
ls.extend(glob.glob('**/*.py', recursive=True))
ls.extend(glob.glob('**/*.trust', recursive=True))

all = []

for file in ls:
    if 'out/' in file:
        continue
    if 'export.' in file:
        continue
    with open(file) as f:
        all.append(f'### {file}\n')
        all.append(f.read().strip())
        all.append('\n')

with open('export.txt', 'w') as f:
    f.writelines(all)

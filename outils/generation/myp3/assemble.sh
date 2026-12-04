#!/bin/sh
# Usage : sh assemble.sh <fichier FR dans ../pei3> <corps EN> -> écrit le .py anglais (styles repris du FR)
python3 - "$1" "$2" <<'PY'
import sys,os
fr=open(os.path.join('../pei3',sys.argv[1])).read()
head=fr[:fr.find('contenu = """')]
open(sys.argv[1],'w').write(head+open(sys.argv[2]).read())
PY

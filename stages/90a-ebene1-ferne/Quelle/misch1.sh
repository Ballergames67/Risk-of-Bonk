# misch1.sh: Ebene 1 mischen mit den im Bild geprüften Vorgaben (t90/fest1.json)
S=/arbeit; cd $S; export FEST="$(cat t90/fest1.json | tr -d '\n')" LISTE="$(cat t90/liste1.txt)" KAPPEN=.003,.003,.01,.08,.12 SELTEN=.5 WEICH=1; python3 t90/eins2.py misch 30,60,150,400,800 1 > t90/log/f1k4.txt; grep verbaut t90/log/f1k4.txt

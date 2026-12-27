#!/bin/bash
# copia di sicurezza: la cartella outputs resta anche dopo un riavvio
mkdir -p /mnt/user-data/outputs/lavoro/sz && cp -ru /home/claude/sz/sor /home/claude/sz/*.py /home/claude/sz/*.sh /home/claude/sz/*.js /mnt/user-data/outputs/lavoro/sz/ 2>/dev/null; mkdir -p /mnt/user-data/outputs/lavoro/sz/nuovi; cd /home/claude/sz/pub && for f in *; do cmp -s "$f" /mnt/user-data/outputs/lavoro/gioco_v177/"$f" || [ "$f" = index.html ] || cp -u "$f" /mnt/user-data/outputs/lavoro/sz/nuovi/; done; echo salvato

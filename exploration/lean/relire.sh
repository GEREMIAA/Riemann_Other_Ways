#!/usr/bin/env bash
# relire.sh : fait relire par Lean les quatre fichiers Stepanov, SommePremiers.lean et Minoration.lean, et contrôle ses réponses.
#
# usage, depuis ce dossier, après « lake exe cache get » :   bash relire.sh
# C'est ce que fait le contrôle automatique du dépôt (.github/workflows/lean.yml).
#
# Pour chaque fichier, on attend : aucune erreur, aucun « sorry », et un nombre connu de réponses
# « depends on axioms », dont aucune ne nomme d'autre axiome que propext, Classical.choice et Quot.sound.
# (Une réponse peut n'en nommer que deux : c'est le cas d'un énoncé de SommePremiers.lean.)
# Le script ne modifie rien : les réponses de Lean vont dans un dossier temporaire.
set -uo pipefail
cd "$(dirname "$0")"

attendus="Stepanov:7 Stepanov2:14 Stepanov3:18 Stepanov4:4 SommePremiers:10 Minoration:6"
tmp="$(mktemp -d)"
echec=0
total=0

echo "Lean : $(lake env lean --version 2>&1 | head -n 1)"
if [ -f lake-manifest.json ]; then
  echo "Mathlib : $(grep -A 12 '"name": "mathlib"' lake-manifest.json | grep '"rev"' | head -n 1 | tr -d ' ",')"
fi
echo

for paire in $attendus; do
  f="${paire%%:*}"
  n="${paire##*:}"
  sortie="$tmp/$f.txt"
  echo "== $f.lean (empreinte sha256 : $(sha256sum "$f.lean" | cut -c1-64))"
  lake env lean "$f.lean" > "$sortie" 2>&1
  code=$?
  cat "$sortie"
  reponses=$(grep -c "depends on axioms" "$sortie")
  # les axiomes nommés, un par ligne ; on compte ceux qui ne sont pas l'un des trois ordinaires
  autres=$(grep "depends on axioms" "$sortie" | sed -e 's/.*depends on axioms: \[//' -e 's/\].*//' | tr ',' '\n' | sed -e 's/^ *//' -e 's/ *$//' | grep -v -x -e propext -e Classical.choice -e Quot.sound | grep -c .)
  erreurs=$(grep -c "error" "$sortie")
  blancs=$(grep -c -e "sorry" -e "sorryAx" "$sortie")
  probleme=""
  [ "$code" -ne 0 ] && probleme="$probleme Lean a répondu par le code $code."
  [ "$erreurs" -ne 0 ] && probleme="$probleme $erreurs ligne(s) d'erreur."
  [ "$blancs" -ne 0 ] && probleme="$probleme Une preuve est laissée en blanc (sorry)."
  [ "$reponses" -ne "$n" ] && probleme="$probleme $reponses réponse(s) sur les axiomes, $n attendue(s)."
  [ "$autres" -ne 0 ] && probleme="$probleme Une réponse nomme un autre axiome que les trois ordinaires."
  if [ -n "$probleme" ]; then
    echo "-> ÉCHEC pour $f.lean :$probleme"
    echec=1
  else
    echo "-> $f.lean : accepté ; $reponses réponses, aucun autre axiome que propext, Classical.choice, Quot.sound"
  fi
  total=$((total + reponses))
  echo
done

rm -rf "$tmp"
if [ "$echec" -ne 0 ]; then
  echo "RÉSULTAT : ÉCHEC. Au moins un fichier n'a pas été accepté comme attendu."
  exit 1
fi
echo "RÉSULTAT : Lean a accepté les six fichiers ; $total réponses sur les axiomes, aucun autre axiome que propext, Classical.choice, Quot.sound."
if [ -n "${GITHUB_STEP_SUMMARY:-}" ]; then
  {
    echo "### Lean a accepté les six fichiers"
    echo
    echo "$total réponses sur les axiomes ; aucune ne nomme d'autre axiome que \`propext\`, \`Classical.choice\`, \`Quot.sound\`."
    echo
    echo "Ce contrôle relit des preuves sur des courbes, sur des sommes de nombres premiers et sur des factorielles. Il ne dit rien de l'hypothèse de Riemann."
  } >> "$GITHUB_STEP_SUMMARY"
fi

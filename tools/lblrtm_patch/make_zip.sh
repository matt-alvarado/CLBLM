#!/bin/bash
# Rebuild the LBLRTM patch zips from this folder.
# The ethanol files ETOH* are byte-identical copies of CLBLM's hx/X052*; they are
# not stored twice in the repo. plots/ethanol_before_after_BT_fin.csv (16 MB, the
# data behind the plots) is not in the repo either; the zips sent to the user have it.
# usage: tools/lblrtm_patch/make_zip.sh OUTDIR     (run from the CLBLM repo root)
set -e
OUT=${1:?usage: make_zip.sh OUTDIR}
H=clblm_data/spectroscopy/xs/hx
mkdir -p "$OUT"
for p in v12.17 isotop.ip; do
  n=LBLRTM_${p}_ethanol_xsfix
  rm -rf "$OUT/$n"; cp -r tools/lblrtm_patch/$n "$OUT/$n"
  x="$OUT/$n/cross-sections/xs"
  cp $H/X052A01 $x/ETOHAT1; cp $H/X052A02 $x/ETOHAT2; cp $H/X052A03 $x/ETOHAT3
  cp $H/X052B01 $x/ETOHBT1
  cp $H/X052C01 $x/ETOHCT1; cp $H/X052C02 $x/ETOHCT2; cp $H/X052C03 $x/ETOHCT3
  (cd "$OUT" && rm -f $n.zip && zip -qr $n.zip $n)
  echo "$OUT/$n.zip"
done

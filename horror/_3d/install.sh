#!/bin/bash
# Cloud par muft tools: Blender 4.5 LTS + MPFB (MakeHuman) + CC0 packs. $T3D mein, GitHub cache hota hai.
set -e; Z="$(cd "$(dirname "$0")" && pwd)"
T3D="${T3D:-$HOME/t3d}"; mkdir -p "$T3D"; cd "$T3D"; export BLENDER_USER_RESOURCES="$T3D/user"
get() { curl -fsSL --retry 5 --retry-all-errors -A "horror3d-builder/1.0" -o "$2" "$1"; }
if [ ! -x blender/blender ]; then
  B=https://download.blender.org/release/Blender5.2; F=$(curl -fsSL $B/ | grep -oE 'blender-5\.2\.[0-9]+-linux-x64\.tar\.xz' | sort -uV | tail -1); echo "$F"
  get "$B/$F" b.tar.xz; mkdir -p blender; tar xf b.tar.xz -C blender --strip-components=1; rm b.tar.xz
fi
if [ "$1" = full ] && [ ! -f packs.ok ]; then
  mkdir -p zips "$BLENDER_USER_RESOURCES"
  get "https://extensions.blender.org/download/sha256:c075b3e9b94b8e5556a5f03f4653602d02ea306de08126e8f55ed6dee28a2dad/add-on-mpfb-v2.0.18.zip" mpfb.zip || get "https://github.com/rohan15mustafa-glitch/remotion-reels-render/releases/download/tools3d/mpfb.zip" mpfb.zip
  echo "c075b3e9b94b8e5556a5f03f4653602d02ea306de08126e8f55ed6dee28a2dad  mpfb.zip" | sha256sum -c
  blender/blender -b --command extension install-file -r user_default -e "$PWD/mpfb.zip"
  get "https://github.com/saturday06/VRM-Addon-for-Blender/releases/download/v4.10.7/VRM_Addon_for_Blender-Extension-4_10_7.zip" vrm.zip
  echo "7ff779e615dba3d67ca1f095d4011f4c9af3653f2c1ea9224cda25fc835e90ff  vrm.zip" | sha256sum -c
  blender/blender -b --command extension install-file -r user_default -e "$PWD/vrm.zip" || echo "VRM addon nahi laga"
  M=https://files.makehumancommunity.org
  for p in asset_packs/makehuman_system_assets/makehuman_system_assets_cc0 functional/visemes02 functional/faceunits01 asset_packs/skins01/skins01_cc0 asset_packs/skins02/skins02_cc0 asset_packs/hair01/hair01_cc0 asset_packs/bodyparts05/bodyparts05_cc0; do
    get "$M/$p.zip" "zips/$(basename $p).zip" || get "${M/files./files2.}/$p.zip" "zips/$(basename $p).zip"; done
  blender/blender -b --python-exit-code 1 -P "$Z/packs.py" -- "$PWD/zips"; rm -rf zips mpfb.zip vrm.zip; touch packs.ok
fi

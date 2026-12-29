#!/usr/bin/env bash
# bash setup.sh <arbeitsordner>: Engine kopieren, Pakete und Stimmen laden
set -e; Q=$(cd "$(dirname "$0")" && pwd); mkdir -p "$1"; cp -r "$Q"/. "$1"/; cd "$1"; mkdir -p out seg models fertig proben
python3 -m venv ve; ve/bin/pip -q install numpy piper-tts sherpa-onnx soundfile pillow
(cd js; npm init -y >/dev/null; npm i three esbuild)
B=https://github.com/k2-fsa/sherpa-onnx/releases/download
for u in tts-models/vits-piper-de_DE-thorsten-high tts-models/vits-piper-de_DE-thorsten_emotional-medium tts-models/vits-piper-de_DE-kerstin-low tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11 asr-models/sherpa-onnx-whisper-small; do curl -sL $B/$u.tar.bz2 | tar xj -C models & done; wait
mkdir -p models/sp; curl -sL $B/source-separation-models/sherpa-onnx-spleeter-2stems-fp16.tar.bz2 | tar xj -C models/sp
(cd js; for p in main:bundle boss:boss_b bruder:bruder_b pov:pov_b schule:schule_b schule2:schule2_b schule3:schule3_b karten:karten_b bus:bus_b bus2:bus2_b oma:oma_b shem:shem_b show:show_b laterne:laterne_b bad:bad_b reise:reise_b augen:augen_b faehre:faehre_b karten2:karten2_b fenster:fenster_b fahr:fahr_b anne:anne_b rad:rad_b mathe:mathe_b silv:silv_b shem2:shem2_b laterne2:laterne2_b bad2:bad2_b reise2:reise2_b take:take_b fenster2:fenster2_b bruder2:bruder2_b pogo:pogo_b profil:profil_b; do node_modules/.bin/esbuild ${p%%:*}.js --bundle --outfile=${p##*:}.js --log-level=warning; done)
echo "Fertig: $PWD"

# Colab/Kaggle prep: VID=v1223 OUT=/content/out bash prep.sh  -> raw.mkv + joins/sil/segs
set -eo pipefail
OUT=${OUT:-/kaggle/working}; mkdir -p $OUT
R=https://github.com/rohan15mustafa-glitch/remotion-reels-render
cd /tmp && rm -rf repo clipsin
git clone -q --depth 1 --filter=blob:none --sparse $R.git repo
cd repo && git sparse-checkout set cloudprep && cd ..
curl -sSL --retry 5 -o clips.zip $R/releases/download/render-$VID/clips.zip
mkdir -p clipsin && unzip -q clips.zip -d clipsin && rm clips.zip
which ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg >/dev/null)
pip install -q onnx-asr onnxruntime huggingface_hub
cd repo && python cloudprep/prep.py $VID /tmp/clipsin $OUT
ls -la $OUT; echo PREP_DONE

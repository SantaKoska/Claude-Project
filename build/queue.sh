# renders films one after another; finished frames are skipped, half-written ones removed first. queue.sh inside11 inside07 ...
cd /home/user/Claude-Project
for b in "$@"; do
  [ -f build/$b/DONE ] && continue
  for f in build/$b/frames/f*.jpg; do [ -e "$f" ] || continue; n=${f##*/f}; [ -f "${f%/*}/a${n%.jpg}.json" ] || rm "$f"; done
  bash build/$b/run.sh && bash build/$b/finish.sh && touch build/$b/DONE && echo "FILM $b $(date -u +%T)" || { echo "STOPPED at $b"; exit 1; }
done

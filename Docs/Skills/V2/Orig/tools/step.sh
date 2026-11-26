#!/bin/bash
# 사용: ./step.sh s <N>  (스프라이트 결과 저장 + 클립 json 만들기)   ./step.sh c <N> (클립 결과 기록)
cd "$(dirname "$0")"
if [ "$1" = s ]; then python3 getres2.py b$2_sprites.json upload/b$2_res.json upload/b$2_sprites.json && python3 make_upload.py clips upload $2 upload/b$2_res.json
else python3 getres2.py b$2_clips.json upload/b$2_cres.json && python3 make_upload.py record upload $2 upload/b$2_cres.json && echo "- 업로드 완료: b$2" >> ../../Orig-Progress.md; fi

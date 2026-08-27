#!/usr/bin/env bash
# Codespace에 접속할 때마다 실행된다.
# 참가자가 Zoom을 보려고 탭을 닫았다 돌아오면 이 스크립트가 다시 불린다.
# 그때 streamlit을 또 띄우면 8501 포트가 이미 점유되어 "엔진 창"에 빨간 에러가 뜬다.
# 저기술 참가자는 거기서 손을 놓으므로, 이미 돌고 있으면 조용히 빠져나간다.
#
# procps(pgrep/pkill)에 의존하지 않도록 PID 파일과 kill -0 만 쓴다.

set -u
PIDFILE="/tmp/streamlit-suup.pid"

if [ -f "$PIDFILE" ] && kill -0 "$(cat "$PIDFILE" 2>/dev/null)" 2>/dev/null; then
  echo ""
  echo "  앱이 이미 실행 중입니다. 오른쪽 미리보기 창을 보십시오."
  echo "  (안 보이면 PORTS 탭에서 8501 옆 지구본 아이콘을 누르세요)"
  echo ""
  exit 0
fi

echo ""
echo "  수업도구를 시작합니다. 잠시만 기다려 주세요..."
echo ""

streamlit run app.py &
STREAMLIT_PID=$!
echo "$STREAMLIT_PID" > "$PIDFILE"

# 터미널이 앱에 붙어 있게 둔다(로그가 보이도록).
wait "$STREAMLIT_PID"

#!/usr/bin/env bash
# uzay KILL SWITCH. Stops the executor immediately and blocks every future send.
#   4/ops/halt.sh            -> block + kill executor (recorder/alarms keep recording: read-only)
#   4/ops/halt.sh --all      -> also stop recorder and alarms
#   4/ops/halt.sh --recorder -> stop only the recorder (no HALT)
#   4/ops/halt.sh --clear    -> remove the local block (only when Claude lifts HALT)
set -u
D="$(cd "$(dirname "$0")/.." && pwd)/run"; mkdir -p "$D"
k() { [ -f "$D/$1.pid" ] && kill "$(cat "$D/$1.pid")" 2>/dev/null && echo "killed $1"; rm -f "$D/$1.pid"; }
case "${1:-}" in
  --clear) rm -f "$D/HALT"; echo "HALT cleared"; exit 0;;
  --recorder) touch "$D/recorder.stop"; k recorder; exit 0;;
esac
date -u +%FT%TZ > "$D/HALT"; echo "HALT file set: $D/HALT (executor will refuse to send)"
touch "$D/guard.stop" "$D/license.stop" "$D/scrap.stop" "$D/improver.stop" "$D/cycler.stop" "$D/geo.stop" "$D/medic.stop" "$D/ventures.stop"; k executor; k guard; k license; k scrap; k improver; k cycler; k geo; k medic; k ventures; pkill -f "4/ops/execute.py" 2>/dev/null && echo "killed stray executor"
if [ "${1:-}" = "--all" ]; then touch "$D/recorder.stop" "$D/alarms.stop" "$D/snapshot.stop" "$D/debris.stop"; k recorder; k alarms; k snapshot; k debris; k opps; k board; fi
exit 0

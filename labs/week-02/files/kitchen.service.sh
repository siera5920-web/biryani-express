#!/bin/sh
# Service script, so that "service kitchen start" works even where systemd is not running (as in Codespaces).
### BEGIN INIT INFO
# Provides:          kitchen
# Short-Description: Biryani Express order app
### END INIT INFO
PID=/run/kitchen.pid
running() { [ -f "$PID" ] && kill -0 "$(cat "$PID")" 2>/dev/null; }
case "$1" in
  start)
    running && { echo "kitchen is already running"; exit 0; }
    setpriv --reuid=kitchen --regid=kitchen --clear-groups "$(cat /srv/kitchen/app/python-path)" /srv/kitchen/app/kitchen_app.py >/dev/null 2>&1 &
    echo $! > "$PID"; sleep 1
    if running; then echo "kitchen started"; else rm -f "$PID"; echo "kitchen could not start, read /srv/kitchen/logs/app.log"; exit 1; fi ;;
  stop) running && kill "$(cat "$PID")"; rm -f "$PID"; echo "kitchen stopped" ;;
  status) if running; then echo "kitchen is running"; else echo "kitchen is not running"; exit 3; fi ;;
  restart) "$0" stop; "$0" start ;;
  *) echo "Use: service kitchen start | stop | restart | status"; exit 2 ;;
esac

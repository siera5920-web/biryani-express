#!/usr/bin/env bash
# Tells a group how far the repair is.
ok() { echo "done     $1"; }; no() { echo "not yet  $1"; }
[ "$(curl -s -o /dev/null -w '%{http_code}' localhost:9000)" = 200 ] && ok "customers get the menu again" || no "customers get the menu again"
service kitchen status >/dev/null 2>&1 && ok "the order app is running" || no "the order app is running"
MODE=$(stat -c '%a %G' /srv/kitchen/menu/menu.json)
case "$MODE" in
  "640 kitchen") ok "only root can change the menu, the app can read it, nobody else can" ;;
  *) no "safe permissions on the menu (now: $MODE, wanted: 640 kitchen)" ;;
esac

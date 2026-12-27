#!/usr/bin/env bash
# Builds the broken server for the Week 2 investigation. Safe to run again: it starts the scene from the beginning.
set -euo pipefail
cd "$(dirname "$0")/files"
SUDO=""; [ "$(id -u)" -eq 0 ] || SUDO="sudo"
$SUDO service kitchen stop >/dev/null 2>&1 || true
id kitchen >/dev/null 2>&1 || $SUDO useradd --system --no-create-home --shell /usr/sbin/nologin kitchen
$SUDO rm -rf /srv/kitchen && $SUDO mkdir -p /srv/kitchen/{app,menu,logs}
$SUDO cp kitchen_app.py /srv/kitchen/app/ && command -v python3 | $SUDO tee /srv/kitchen/app/python-path >/dev/null
$SUDO cp kitchen.service.sh /etc/init.d/kitchen && $SUDO chmod 755 /etc/init.d/kitchen
echo '{"chicken": 450, "beef": 520, "family": 1650}' | $SUDO tee /srv/kitchen/menu/menu.json >/dev/null
$SUDO python3 make_access_log.py /srv/kitchen/logs/access.log
printf '18:00:00 INFO the order app is open on port 9000\n20:02:04 ERROR cannot read /srv/kitchen/menu/menu.json: Permission denied\n20:02:09 ERROR the order app has stopped\n' | $SUDO tee /srv/kitchen/logs/app.log >/dev/null
$SUDO chown -R root:root /srv/kitchen && $SUDO chown -R kitchen:kitchen /srv/kitchen/logs
$SUDO chmod 600 /srv/kitchen/menu/menu.json                      # this is the fault: the app may no longer read the menu
echo "Friday, 8:10 pm. Customers cannot order. The server is yours: start with  cd /srv/kitchen"

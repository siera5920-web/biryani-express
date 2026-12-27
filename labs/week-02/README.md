# Week 2 lab: the server at 8:10 pm

Friday evening. Customers see an error page instead of the menu. Haris is on a bus and calls you: "Log in and tell me what you see." Work in your group: one person types, one reads aloud, then change places after clue 3.

**Start:** open the terminal of your Codespace and type `./labs/week-02/start.sh`. If you get lost, type `cd /srv/kitchen`. If you want to begin again, run the start script once more.

## Clue 1. Look around
| Type | What it does |
|---|---|
| `cd /srv/kitchen` | go to the folder of the order app |
| `pwd` | show where you are |
| `ls -l` | list what is here, with details |
| `curl localhost:9000` | ask the app for the menu, as a browser would |

You should see three folders, `app`, `logs` and `menu`. The last command answers *Failed to connect*: nobody is at the door.

## Clue 2. Read the log
`tail logs/app.log` shows the last lines of a file.

```
18:00:00 INFO the order app is open on port 9000
20:02:04 ERROR cannot read /srv/kitchen/menu/menu.json: Permission denied
20:02:09 ERROR the order app has stopped
```
**Write down:** what happened, and at what time?

## Clue 3. How many customers were turned away?
The file `logs/access.log` has one line for every visit. Try these one after the other:

| Type | What it does |
|---|---|
| `wc -l logs/access.log` | count the lines |
| `tail -5 logs/access.log` | show the last five visits. The last number is the answer the customer got |
| `grep ' 50[02]$' logs/access.log` | show only lines that end with 500 or 502, the failed visits |
| `grep ' 50[02]$' logs/access.log \| wc -l` | count them. The pipe hands the lines from `grep` to `wc` |

**Check yourself:** 2,000 visits, 100 of them failed.

*Fast groups:* which area was hit hardest? `grep ' 50[02]$' logs/access.log | cut -d' ' -f2 | sort | uniq -c | sort -rn`

## Clue 4. Who may read the menu?
`ls -l menu/menu.json` answers `-rw------- 1 root root ...`

Read the letters in groups of three: the owner may read and write, the group may do nothing, everybody else may do nothing. The owner is `root`, but our app runs as the user `kitchen`. It is not allowed to read its own menu.

The repair has two parts:

| Type | What it does |
|---|---|
| `sudo chown root:kitchen menu/menu.json` | the file still belongs to root, and now also to the group `kitchen` |
| `sudo chmod 640 menu/menu.json` | owner: read and write. Group: read. Everybody else: nothing |

Somebody on the internet will suggest `chmod 777`. That lets everybody change the prices. Do not use it here or anywhere else.

## Clue 5. Is the app running?
| Type | What it does |
|---|---|
| `service kitchen status` | ask whether the app is running |
| `sudo service kitchen start` | start it |
| `curl localhost:9000` | ask for the menu again |
| `ps aux \| grep kitchen_app` | find the program in the list of running programs. Look at the first column: which user runs it? |

**Finish:** go back to the course folder and run `./labs/week-02/check.sh`. Three lines should start with *done*.

## Hand in
Four sentences for Haris: what the customers saw, since when, what the cause was, and what you changed.

---
*No internet today?* Use this page. All outputs are printed above. Write the command for every clue on paper and explain it to another group.

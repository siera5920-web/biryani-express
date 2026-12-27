# Week 1: your first order

You create a GitHub account, copy this project, start it on a computer in the cloud and place an order. Then you lose one file, as Zoya did, and bring it back. Work in groups of 2 to 4 with one laptop. You need Chrome or Edge, a phone, and an email address that you can open now. The numbers in the pictures belong to the numbers of the actions.

Steps 1 to 13 belong to the first class, steps 14 to 17 to your own project.

## Step 1: Create your account

*GitHub*

1. Open **github.com/signup** and follow the questions.
2. Email: an address that you keep after graduation.
3. Password: 15 characters or more, used nowhere else.
4. Username: public, so choose a name that fits on a CV. Good: `ayesha-khan`.

Write down: **Our username**

**You should see:** A message in your mailbox. After it, your own start page on GitHub.

You have an account already? Sign in and help your neighbor.

> **Stuck?** GitHub does not create the account: try another browser, or the hotspot of your phone. The address is refused: it may have an account already, so reset the password.

## Step 2: Confirm your email address

*GitHub*

1. Click your picture at the top right, then **Settings**, then **Emails**.
2. If you see the word **Unverified**, click **Resend verification email** and open the link in the message.

![GitHub settings, page Emails: the second address is not verified yet](pictures/email-verify-button-2.png)

**You should see:** Your address, without the word Unverified.

## Step 3: Switch on the second lock

*Phone and browser*

1. Click your picture, **Settings**, **Password and authentication**.
2. Click **Enable two-factor authentication**.
3. Scan the square code with an authenticator app on your phone and type the six digits.
4. Download the **recovery codes**. Keep them in a safe place, not only on the same phone.

![GitHub settings: the square code for the authenticator app, blacked out](pictures/ghes-3.8-and-higher-2fa-wizard-app-click-code-3.png)

**You should see:** GitHub asks for a code when you sign in next time.

In the picture the code is black, because nobody else may see it.

No time in class? Do this step at home. The next steps work without it.

## Step 4: Make your own copy

*GitHub*

1. Open the link of the course project. Click **Use this template**.
2. Choose **Create a new repository**. Not the second line: it starts the project without your own copy.
3. Owner: your username. Repository name: `biryani-express`.
4. Choose **Public** and click the green button at the bottom.

![The button Use this template and its menu](pictures/use-this-template-button-12.png)

![New repository: owner and name](pictures/create-repository-name-3.png)

**You should see:** The same files, now under your own name. At the top left stands **your name / biryani-express**.

## Step 5: Start your codespace

*GitHub*

1. In **your own copy** click **Code**.
2. Open the tab **Codespaces**.
3. Click **Create codespace on main**.

![The menu Code with the tab Codespaces and the button Create codespace on main](pictures/who-will-pay-123.png)

**You should see:** A new tab. The first start takes a few minutes, then an editor opens.

While you wait: in which folder is the customer page, and in which one the ticket printer?

> **Stuck?** Nothing happens for more than five minutes: load the tab again.

## Step 6: Look around while it starts

*Editor*

1. **Files** of your copy
2. **Editor:** here you read and change a file
3. **Terminal:** here you type a command
4. The sign `$`: the terminal is ready

**You should see**

![The editor with the files on the left, the open file at the top and the terminal at the bottom](pictures/editor-1234.png)

## Step 7: Start the app

*Terminal*

1. Click into the terminal, type `./run.sh` and press Enter.
2. Leave this tab open. The app runs as long as you do not close it.

**You should see**

```
Biryani Express is open.
  Customers: http://localhost:8000
  Kitchen:   http://localhost:8000/kitchen.html
Kitchen printer is on, waiting for orders
```

> **Stuck?** `Permission denied`: type `bash run.sh`. `command not found`: a dot, a slash, `run.sh`, and no spaces.

## Step 8: Open the customer page

*Editor*

1. Click **Open in Browser** in the message at the bottom right.
2. No message? Open the tab **PORTS** beside the terminal and click the small globe.

![The message: Your application running on port 8000 is available](pictures/toast-1.png)

![The tab PORTS with the globe that opens the page](pictures/quickstart-forward-port-2.png)

**You should see:** The menu with eight dishes, in a new tab.

Do not type `localhost:8000` into your browser. The app runs in the cloud, not on your laptop.

## Step 9: Order something

*App page*

1. Choose at least two dishes with the orange plus.
2. Click **Place order**.
3. Write down your order number and the total.

Write down: **Order number:  BX-**

Write down: **Total:  Rs**

**You should see**

![Customer page with two dishes in the basket](pictures/basket-12.png)

![Order page with the order number](pictures/order-3.png)

Now change places: the next person types.

## Step 10: Find your order in two more places

*Terminal*

1. Look into the terminal. The ticket printer has written a ticket. Is it your number?
2. Hold **Ctrl** (on a Mac **Cmd**) and click the second address in the terminal. The kitchen board opens.

Click **Next step** on the board once and look at the customer page. What has changed?

**You should see**

```
---- BX-EVPV3 ----  F-10
  2 x Beef Biryani
  1 x Raita
```

![Kitchen board with one order](pictures/kitchen-one-order-2.png)

> **Stuck?** The customer page opens instead of the board: write `kitchen.html` at the end of the address.

## Step 11: Lose one file

*Editor*

1. Open the folder `web` and click `app.js` with the **right** mouse button.
2. Choose **Rename**, write `app.js.old` and press Enter.
3. Go to the customer page and load it again.

What does the terminal say about it?

**You should see**

![The list of files with the menu of a right click on app.js](pictures/rename-menu-12.png)

![The customer page without a menu](pictures/no-menu.png)

The restaurant is open, but the menu is gone. This is what the customers saw on Chaand Raat.

## Step 12: Bring it back

*Editor*

1. Start a stopwatch.
2. Give the file its old name: `app.js`.
3. Load the customer page again and stop the time.

Write down: **Our time, seconds**

**You should see:** The menu is back.

On Chaand Raat the same repair took 186 minutes. Write down two reasons:

## Step 13: Stop your codespace

*GitHub*

1. Click into the terminal, hold **Ctrl** and press **C**.
2. Open **github.com/codespaces** and click the three dots beside your codespace.
3. Choose **Stop codespace**. Not Delete.

![The list of codespaces with the menu behind the three dots](pictures/stop-codespace-webui-23.png)

**You should see:** Biryani Express is closed. Later the green word **Active** disappears.

Your files stay. A free account has 60 hours a month on the small machine, as of December 2026. A codespace that nobody uses stops by itself after 30 minutes.

## Step 14: Create a repository for your project

*GitHub*

1. Click the plus at the top right, then **New repository**.
2. Owner: **one** member of the group. A short name that says what the project is, for example `smart-attendance`.
3. **Private**, if the code must stay in the group. **Public**, if you want to show it.
4. Switch on **Add README** and click **Create repository**.

![The plus sign at the top right with New repository](pictures/repo-create-global-nav-update-1.png)

![New repository: owner and name](pictures/create-repository-name-2.png)

**You should see:** A project with one file, `README.md`. It is the first page of the project: what it is and how to start it.

Write down: **Our repository: github.com/**

## Step 15: Invite your group

*GitHub*

1. In the new repository open **Settings**, then **Collaborators**.
2. Click **Add people**, type a username, choose the person and confirm.
3. Every member opens the email and **accepts** the invitation.

![The tabs of a repository, Settings is the last one](pictures/repo-actions-settings-1.png)

![The menu of the settings with Collaborators](pictures/rulesets-settings-1.png)

**You should see:** Every name of your group in the list.

Private project? Invite your instructor, too.

> **Stuck?** No email: look into the mailbox that belongs to the GitHub account, and into its spam folder. No tab **Settings**: only the owner sees it.

## Step 16: Put your starting point on GitHub

*GitHub*

1. On the first page click **Add file**, then **Create new file**.
2. Name: `docs/baseline.md`. The slash makes a folder.
3. Write the lines on the right with your own answers from sheet 4.
4. Click **Commit changes**, write a message such as `Add our starting point`, and confirm.

![The files page with the button Add file](pictures/add-file-buttons-1.png)

![A new file in the browser: the name at the top, the button Commit changes at the right](pictures/new-file-preview-24.png)

**You should see**

```
# Our starting point

- Way of a change: laptop, USB stick, lab computer, teacher
- Steps by hand: 5
- A new version reaches a user: once a month
- It last broke: before the demo, a file was missing
- Time until it worked again: 4 hours
- Who noticed it first: the teacher
```

GitHub shows the page with a heading and a list.

## Step 17: Look at the history

*GitHub*

1. On the first page click the number of **commits**.
2. Click your own line.

![The number of commits on the files page](pictures/commits-page-1.png)

**You should see:** What has changed, who did it, and when. New lines are green.

## If you have time

**A whole evening in one minute.** Keep the app running, open a second terminal with the plus sign, and watch the kitchen board:

```
$ python load/rush.py normal
A normal evening: 300 minutes of orders squeezed into 60 seconds
orders sent 781 · failed 0 · typical 6 ms · slowest 5% above 8 ms
```

**Is the order still there?** Close the app with Ctrl and C, start it again, and load the kitchen board. Which part of the app has kept your order?

## If something looks different

| You see | Do this |
|---|---|
| `already open in another terminal` | The app is running. Open the customer page, or close the app in the other terminal with Ctrl and C. |
| The page asks you to sign in | Use the GitHub account that made the codespace. Other accounts cannot open the page. |
| The menu is still there after step 11 | Look at the name of the file. It must be `app.js.old`. Then load the customer page again, not the kitchen board. |
| The codespace does not start | Load the tab again. If that does not help, delete the codespace at **github.com/codespaces** and do step 5 again. Your copy on GitHub stays as it is. |

*Pictures of GitHub: [GitHub Docs](https://github.com/github/docs), license CC BY 4.0, numbers added. All others: this project.*

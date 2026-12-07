---
title: "Money Pocket: A Simple Spending Tracker"
date: "2026-11-25"
tags: [react, javascript, vite, firebase, pwa]
summary: "A small spending tracker web app that installs on my phone's home screen, with multiple currencies, spending charts and Excel export, built with React, Vite and Firebase."
image: "/static/img/money-pocket/screens.jpg"
---

<!-- REVIEW before publishing: the reason for building it (paragraph 2 of the Overview) and the "How I built it with Claude Code" section are my best guesses from the repo. Please check them, then delete this comment. -->

![Money Pocket's main list, spending chart and add transaction screens](/static/img/money-pocket/screens.jpg)
_The main list, the spending chart, and the "Add transaction" sheet. Screenshots use made-up sample data._

## Overview

Money Pocket is a simple personal spending tracker. You log what you spend (and the money that comes in), and it shows your balance, a list of transactions grouped by day, and a breakdown of where your money went.

I built it because I wanted something quick enough to log a purchase right after paying, without the clutter of most budgeting apps. As a student moving between Singapore and Thailand, I also needed it to handle more than one currency at a time.

See the full source code [here](https://github.com/parinwarishui/money-pocket).

## Features

- **Spending and income:** log spending with a category, amount, currency and an optional note, and log money coming in (like an allowance, or a friend paying me back) separately.
- **Multiple currencies:** each currency keeps its own running balance, so SGD and THB never get mixed together.
- **Filters:** filter the list by type (spending or income), by category, and by day, week, month or year.
- **Spending charts:** see spending by category for any day, week, month or year, per currency.
- **Custom categories:** add, rename or delete spending and income categories, each with its own icon.
- **Excel export and import:** back up everything to an Excel file, or import one, with the option to overwrite rows that already exist.
- **Works like an app:** it can be added to the phone's home screen as a Progressive Web App and keeps working offline.

## Architecture

| Component       | Technology                            | Purpose                                                           |
| --------------- | ------------------------------------- | ----------------------------------------------------------------- |
| Frontend        | React 19, Vite                        | Single-page app, components for the list, forms, charts, settings |
| Sign-in         | Firebase Authentication               | Google sign-in                                                    |
| Data storage    | Cloud Firestore                       | Each user's transactions, categories and settings                 |
| Offline support | Firestore local cache, service worker | Works without a connection and syncs later                        |
| Backup          | SheetJS (xlsx)                        | Export to and import from Excel                                   |
| Testing         | Vitest, Testing Library               | Unit tests for sorting, grouping, import/merge and reset          |
| Hosting         | Netlify                               | Builds and serves the site                                        |

## From localStorage to Firebase

The first version kept everything in the browser's localStorage. That was simple, but it meant my data only lived on one device, and clearing the browser would wipe it.

So I moved the data to Cloud Firestore, with Google sign-in. Each user's data lives under their own `users/{uid}` document, and the Firestore security rules only let a signed-in user read or write their own data. Firestore's local cache keeps the app working offline and sends any changes once the connection comes back.

```js
// firestore.rules: each user can only touch their own data
match /users/{uid} {
  allow read, write: if request.auth != null && request.auth.uid == uid;
}
```

One tricky part was signing in from the home screen app on an iPhone. Pop-up sign-in doesn't work there, and redirect sign-in breaks on Safari when the sign-in page is on a different domain. The fix was to serve Firebase's sign-in pages from the app's own domain through a Netlify redirect.

## Settings and Backup

![The settings screen with account, Excel backup and category management](/static/img/money-pocket/settings.jpg)
_Settings: account, Excel export and import, and managing categories._

## Tech Stack I Learned

- **React**: components, state, and using Context to share data (the signed-in user and the app's data) across the whole app.
- **Vite**: the dev server, environment variables (`VITE_` prefixed), and building for production.
- **Firebase**: Google sign-in, structuring data in Firestore, writing security rules, batched writes, and offline persistence.
- **Progressive Web Apps**: the web app manifest and service worker that let it install on a phone and run offline.
- **Testing with Vitest**: writing tests for the parts that are easy to get wrong, like sorting and grouping by date, and merging imported data.

## How I Built It with Claude Code

I used Claude Code, Anthropic's AI coding assistant, to help build this app, and I think it's only fair to say so. I decided what the app should do and how it should look and feel, based on what I actually needed when logging my own spending. Claude Code helped me write a lot of the React and Firebase code, which were both fairly new to me.

The most useful part was working through problems I didn't know how to approach yet, like moving the data from localStorage to Firestore, or figuring out why Google sign-in kept failing on my iPhone. I'd explain the problem, read through what it suggested, test it on my own phone, and go back with what still wasn't working. I also asked it to add tests for the features I was most worried about breaking.

Some of it still took me a while to fully understand, especially the Firebase security rules and the sign-in redirect setup. But building it this way, step by step and testing on my own device, taught me much more than following a tutorial would have.

## Limitations & Future Considerations

- There's no budgeting yet, like setting a monthly limit for a category and getting warned when I'm close.
- Balances are kept per currency and never converted, so there's no single total across currencies.
- Bank statement import was in an early version, but I removed it to keep things simple. It might be worth bringing back properly.

## Links

- [GitHub Repository](https://github.com/parinwarishui/money-pocket)

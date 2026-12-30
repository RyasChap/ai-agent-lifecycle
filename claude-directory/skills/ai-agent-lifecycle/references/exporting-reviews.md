# Getting reviews out of a store

The user does the export, because it needs their sign-in. Give them the steps for the one place that fits, a line at a time, then add the file. Menus move: if
a step doesn't match what they see, read the service's current help page with them. Checked December 2026.

**Whose reviews?** Rivals' reviews need a review tool, because the stores only give developers their own. Their own reviews are free.

## Rivals, on the App Store or Google Play

**Appfigures**
1. Sign up at appfigures.com. Open **Manage**, then **Tracked Apps**, then **Add Competitors**. Search for the rival, pick it, repeat, and press **Track apps**.
2. Open its reviews. Choose 1 to 3 stars and the last year or two.
3. Download as **CSV**.

**AppFollow**
1. Sign up at appfollow.io and add the rival's app.
2. Open the **Reviews Feed** and filter to 1 to 3 stars.
3. Press **Export** and choose **CSV**, not XLS. Its free plan can't export.

Before they pay for either, have them check that their plan exports a rival's reviews, not only their own. One month is usually enough.

**No budget?** They open the rival's store page, read the low-star reviews, and paste the ones that matter into a file with three columns: `rating`, `date`, `review`. Twenty real
ones beat none. Say the sample is small and hand-picked.

## Their own app, on Google Play

1. In [Play Console](https://play.google.com/console), open **Manage account**, then **Play apps reports**, then **Reviews**.
2. Pick the app, then the year and month. There's one CSV for each month, so download the last six to twelve.
3. They give you each file as it is. The text is in an odd format (UTF-16), so read it as that if it looks broken.

## Their own app, on the App Store

App Store Connect shows reviews under the app's **Ratings and Reviews**, but Apple's help lists no download button. Three ways round it:
- **A review tool** connected to their account, such as the two above, then its CSV.
- **Apple's own API.** They make a key in App Store Connect under **Users and Access**, and keep it in an environment variable, never in the chat. With their yes, call
  "List all customer reviews for an app", read only, and save the answer as a `.json` file.
- **Paste them** into the three-column file.

## Something that isn't a phone app

For a website, a web app, a shop or a service, look where its customers already talk: G2, Capterra, Trustpilot, Product Hunt, Reddit, Shopify's or Chrome's store, GitHub issues.
Some let an owner export their own reviews, so look for that first. For a rival's, read what the site's terms allow, or have the user paste what they find.

## Then

Copy the file into `.ai-agent-lifecycle/research/`, without the reviewers' names. Each row needs a star rating and some text: leave out the rest and say how many. Give each a number, and write down where the file
came from and the date. Then go on with step 4 in `references/validate.md`.

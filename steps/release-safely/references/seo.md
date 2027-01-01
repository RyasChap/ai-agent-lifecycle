# Getting found

Someone looks for what this does, and finds it. That's a website in search, a listing in a store, or an answer from an AI assistant. Start before launch: search takes weeks to notice a new site.

## First, the words people use

1. Write down who is looking and what they'd type. Take the words from real places: low-star reviews of rivals, support messages, the interview, questions people ask in forums.
2. Pick one main search for each page. Two pages after the same search compete with each other.
3. Search for it yourself. What kind of page comes up: a tool, a guide, a list? If yours is a different kind, it has little chance there.
4. Never give a search volume you didn't look up, and never promise a position. Nobody controls that.

## A website

**Should everyone see this page?** Open it signed out first. One that shows people's own things, or an app's working screen, isn't a front page: say so before anything else.

**Not online yet?** Run it here and check what you can: the words, title, headings, links and speed. List what has to wait for the live site.

Work in this order. A page that can't be read gains nothing from better words.

| Check | How to prove it |
|---|---|
| Search engines may read it | No `noindex` left from testing, nothing important blocked in `robots.txt`, no sign-in in front. Look at the live site, not the code |
| The words are in the page | Fetch it without running JavaScript. If the main text is missing, render it on the server |
| One address for each page | Redirect the old ones, and name the main one with a canonical link |
| A title and a description of its own | The title says what this page is. Two pages never share one |
| It says what it is | One main heading, in the words people use, in the first screen |
| It's reachable | A real link from another page, and a line in `sitemap.xml` |
| It's fast and works on a phone | the full skill's `speed` guide. For a phone: a viewport tag, and no sideways scrolling at 390 pixels |
| It looks right when shared | Title, description and picture for link previews. Paste the link somewhere and look |

Then connect [Google Search Console](https://search.google.com/search-console) and Bing Webmaster Tools, both free, and send the sitemap. That needs the user's account, so give them the steps.

Structured data can earn a richer result, such as a price or a rating. Mark up only what people can see on the page. Never invent a rating or a review.

**What to write.** Pages that answer something only this product or person knows: a real example, a measured result, an honest comparison. Don't make a page for every spelling of a search. Google counts mass-produced pages as spam, whoever writes them.

## Answers from AI

For Google's AI results, [Google says](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) it's still ordinary search work: the page has to be indexed and allowed to show a snippet. It says its search doesn't use `llms.txt`, and that splitting text into chunks or rewriting it for AI isn't needed. Don't sell the user any of those as a fix.

Other assistants have crawlers of their own. Check that `robots.txt` doesn't block the ones the user wants, and leave that choice to them. Then, if you or the user can open some, ask a few assistants the question a customer would, and write down what they said and when. It changes from day to day, so one answer proves little.

## A store listing

Checked December 2026.

| | App Store | Google Play |
|---|---|---|
| Name | 30 characters | 30 characters |
| Next line | Subtitle, 30 | Short description, 80 |
| Search words | A keyword field, 100, with commas and no spaces between | No such field |
| Description | Don't add words just for search | 4,000. No lists of keywords |
| Not allowed | Rivals' names, or trademarks you can't use | "#1", "best", prices or deals in the title |

**The icon, the screenshots and the app behind them** follow Apple's Human Interface Guidelines and Google's quality rules: `references/apps.md`. Go through it before you write a word, because a good line can't save a screen that looks wrong on the device.

- **The first screenshots do the selling.** One benefit on each, in words readable at the size they show in search, over a real screen.
- Don't repeat a word in the keyword field. Leave out "app" and the category's name.
- Ratings count. Ask after something went well, with the system's own prompt, and never pay for reviews or ask only happy people.
- Translate the listing before the app, for countries that already download it.

## Did it work?

Write down today's numbers first. In Search Console: searches seen, clicks and which words. In a store: views and installs. Change one thing at a time, wait a few weeks, and compare. No numbers yet? Say so, and set a date to look.

Once they've picked, fix what's in the project yourself. Anything that changes a live site or a listing waits for a yes.

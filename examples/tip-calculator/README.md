# A bug the tests miss

A tiny page with a bug left in on purpose. Its three tests pass, but type a word instead of a number and it says "Tip: $NaN".

```bash
node --test examples/tip-calculator/tip.test.js   # 3 pass
node examples/tip-calculator/try-it.js            # shows the bug, needs Playwright
```

`what-it-saw.png` is the real screenshot from the second command. A script drives the browser here, not an agent.

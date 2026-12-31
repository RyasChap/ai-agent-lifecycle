# Websites, web apps and APIs

**In the address**
- **Changed ids and parameters.** Change an id, account, price, role or page number in the URL or body. Does the server check
  that this person may see or change *this* record? Guessing isn't the problem, missing checks are. *(A01, API1, API5)*
- **Open redirects.** `next`, `return` and `url` parameters only lead to your own pages. Try another site's address
  without its first part, with one slash missing, and with the slash the wrong way round. *(A01)*
- **Addresses the server opens (SSRF).** Can someone make it call `localhost`, a private address or the cloud's metadata
  address, directly, after a redirect, or through DNS? *(A01)*
- **Path tricks.** `../`, `%2e%2e%2f`, absolute paths and links in anything that becomes a file name. *(A01)*
- **Secrets in URLs.** Tokens or personal data in an address end up in logs, history and other sites. *(A01, A04)*

**In the browser and its console**
- **Rules kept only in the browser.** Hidden buttons, disabled fields, prices, roles, limits and form checks can all be changed
  in the console. Repeat each request without the page: does the server still refuse? *(A01, A06)*
- **What the console can read.** Tokens in local storage or global variables, secrets in the bundle, source maps, debug
  output, and personal data the page never shows. *(A02, API3)*
- **Script injection (XSS).** Stored, reflected and in the page's own code: text put on the page as raw HTML,
  text run as code, links that hold code, unescaped templates, uploaded SVG or HTML. *(A05)*
- **Tricking someone into pasting code (self-XSS).** You can't stop it, so limit the harm: `HttpOnly` cookies, a content security
  policy, and asking for the password again before anything serious. *(A06)*
- **Messages and prototypes.** `postMessage` checks who sent it. Merging objects from outside can't set `__proto__`. *(A08)*

**Requests and sessions**
- **Forged requests (CSRF).** Changes that rely on a cookie need a token or a same-site cookie, and never happen on GET. *(A01)*
- **Cross-origin access (CORS).** No reflecting any origin, above all when it sends the sign-in along. *(A01, A02)*
- **Sessions.** `HttpOnly`, `Secure` and `SameSite` cookies, a new id at sign-in, and really ended at sign-out. For JWTs: the
  algorithm is fixed, the signature, expiry and audience are checked. *(A07)*
- **Guessing.** Limits on sign-in, reset and codes. The answer doesn't reveal whether an account exists. *(A07, API2)*
- **Extra fields.** Sending `isAdmin: true` or another person's id in the body changes nothing. *(API3)*
- **Limits.** Page size, upload size, query depth, cost per person. *(API4)*
- **Template injection.** Outside text is never the template itself. *(A05)*
- **Webhooks.** The signature is checked, and an old one can't be sent again. *(A08)*
- **Settings.** Debug mode, stack traces, directory listing, default accounts, security headers, unused routes. *(A02)*

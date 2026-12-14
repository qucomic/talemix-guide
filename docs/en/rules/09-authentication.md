# Rule authentication v1

This protocol is used for the site account, not the iKan account system. Only one current session is saved for each rule; the password is defaulted and is only encrypted after the user has opened it on its own initiative. The new certificate is written to the Platform for Secure Storage, Rule JSON only saves the authentication method.

## Editor Location

Both the mobile and the desktop end can edit the full authentication object in " Edit rules login " , certifier configuration (JSON) " ; the help button to explain the protocol field. `auth` will automatically be brought in, save with the edit 'JSON ' and leave empty or fill in `{}` to remove the configuration. Illegal JSON, non-object, unsupported version of the protocol and the wrong top structure will prevent the original rule from being saved and preserved.

Only the authentication method is filled here, without the actual password or Token; the actual proof is kept independently through the Access Rules.

## Minimum API login

Below `auth` Object can be placed in normal iKan rule. Example uses example.com, where the actual address needs to be configured according to the target site.

```json
{
  "version": 1,
  "entries": [{
    "id": "password",
    "type": "api",
    "label": "账号登录",
    "fields": [
      {"name": "email", "label": "邮箱"},
      {"name": "password", "label": "密码", "secret": true}
    ],
    "request": {"url": "https://api.example.com/auth/sign-in", "method": "POST"},
    "success": {"path": "code", "equals": 200},
    "extract": [{"name": "accessToken", "source": "body", "path": "data.token", "required": true}]
  }],
  "inject": [{
    "header": "authorization",
    "template": "{{accessToken}}",
    "origins": ["https://api.example.com"],
    "pathPrefix": "/"
  }],
  "check": {
    "request": {"url": "https://api.example.com/users/profile"},
    "success": {"path": "code", "equals": 200}
  },
  "expired": {"status": 401}
}
```

`version` Current Only Support `1`, other versions clearly report errors. The entry is `api`、`manual`、`webview`; multiple access points are selected by the user.API Not required for login `loginUrl`，`fields` It's... `name` is the submitting field name. The login request merges the table field after the calculation of the dynamic header to JSON Encoding submission; visible Content-Type retains original values and fills with default type only when missing (some sites check charset case);`encoding: "form"` Change UTF-8 Form code, keep quotes,`&`, Chinese, etc.`request` Use existing URL / object of request / `@js:` Address syntax, support `loadJs` and CryptoJS. Do not spell a password string in JS.

## Ripping and pre-requesting

The extract item is supported by an internal certificate of identification, `name` and the default for `required` is `true`. `persist: false` indicates that it is used only for this process; the default for regular login withdrawal is permanent and the pre-request is ad hoc.

| `source` | Configure | Source |
| --- | --- | --- |
| `body` | `path` | JSON responder to client authentication request |
| `header` | `key`, optional `path` | Client authentication response header, name is not case sensitive; `path` parsing header JSON |
| `cookie` | `key` | API Responds to Set-Cookie, or controlled WebView to the currently allowed source Cookie |
| `localStorage` | `key`, optional `path` | Controlled WebView Current permitted source |
| `sessionStorage` | `key`, optional `path` | Controlled WebView Current permitted source |
| `manual` | `name` Corresponding Fields | Native Interface Manual Input |

`path` Support point path (%1)`data.token`and JSONPath（`$.data.token`. The storage value is JSON First read from string `key`Again. `path` Reads the internal field. You must be proof that you are empty and you are not allowed to log in.

Top level `prepare` is a maximum of five sequential requests: each contains `request`, optional `success` and `extract`. The pre-requested Cookie saves at the corresponding rule session and the extracted provisional value of CSRF can be injected into the head or body of the next request by `{{csrfToken}}`. The reference is replaced by the client at the end of the script and is not provided as a JS global variable. The authentication request always has a time limit.

`manual` Entry declaration `fields` and `extract`For example, one `name: "accessToken"` . The password-type input box and the extract entry with the same name.`webview` Entry declaration `url`Exact `origins` with the extract entry; user click " Finish Login " to trigger extraction.WebView Read within the allowed source to prevent jump to undeclared source. Different rules use isolated temporary browser sessions.iOS/macOS From Current Private WebView Can not open message HttpOnly;Android/Windows currently read only the current page in Cookie, not extractable HttpOnly. The client does not return to the global Cookie repository. The external browser of the system and the third-party web page are free of charge.XHR The text message, scan, and authentication code of the website can be accessed by the user on the web site. API The multi-step challenge is outside the scope of the current period.

## Optional registration entry and account password

Configure the option `registration` in `auth`, separated from login `entries`:

```json
"registration": {
  "url": "https://example.com/register",
  "origins": ["https://example.com"]
}
```

When configured valid, the login page displays a " register account number " ; it is hidden when not configured. URL must be an absolute HTTPS address within the permitted source; `origins` contains protocols, domain names and ports accurately, and cannot be filled in any path. A visible list of sources is required when cross-source verification is required. The client uses an independent temporary WebView, limiting page navigation, prohibiting new windows and not injecting existing login documents; does not intercept or extract a registration network response, does not read the registration password, does not automatically determine success, does not login, does not automatically login, and the user returns to login after completion. This configuration does not include the registered source in the Token injection range. When a registered web page is not confirmed, do not create a registered link.

API Original form provides two client-end switches without adding rule fields: Remember account default opening and password default closing. Only after login is successful saves the ticked field; the password is hidden and not submitted automatically next time only prefills. Switch changes can immediately delete the saved field and do not capture the pending input. Field values are used independently. `login-forms` Secured storage of naming spaces, separates the login entry from the login entry and binds the login target; does not appear in the rules, export files, scripts or logs. Exiting login and deleting the rules cleans up all memory forms of the rule. The web page, manual Token entrance does not display the two switches.

The password default agreement is still valid, and the only new exception is the user's initiative to open the Remember Password; the page file will change with the switch. The help of the authentication rule editor syncs these fields. After loading up the updated code, re-enter the login page to initialize the new form.

## Use and refreshing of certificates

`inject` For each specified request, `header`, `template`, HTTPS `origins` and optional `pathPrefix`. The original value is `{{accessToken}}`, Bearer uses `Bearer {{accessToken}}`, Cookie can use `header: "cookie"` and template `sid={{sessionId}}; csrf={{csrfToken}}`. Multiple certificates can be combined in a template. Only sent within the declared protocol, domain name, port and path range is allowed, and CDN is to be configured independently. Rule configurations/source changes will be missing and will require re-entry.

The order of execution is " Generate actual requests and dynamic signatures > > . Client injects the proof to send. The dynamic head refuses to send when the authentication head is the same as the authentication head, preventing silent overlay. Regular content/authentication HTTP does not automatically re-direct (including co-sources) when requesting to carry the authentication head, the rules should provide a final HTTPS address; non-authenticated cross-source jump removes the head of the original request. Search, discovery, directory, body text and picture uses the UACP channel; the object of the picture will only declare the independent head that the picture really needs and will not copy API authorization.

`check` consists of `request`, `success`; it is only saved by testing after extracting a certificate. Conditions can be specified as HTTP `status` or as a responder `path` + `equals` / `nonEmpty`. HTTP non-2x has always failed. `expired` uses the same condition format and is considered invalid only if it is clearly matched; do not define all 403 or parsing errors as not login.

Optional `refresh` Also includes `request`、`success`、`extract`. The same rule is shared with a request for a refreshing and late old Token response with updated certificates. Automatically replays up to a maximum, only once GET/HEAD；POST The side-effects of login, purchase, etc. are not automatically reset. `retryRequest`, it is a request address rule that re-values;`result` It's the original request. `{url, method, headers, body}`, the time/nonce/signature must be recreated. The caller is requested to return when the re-signing entry is not provided. Refresh does not retrace; network error does not directly remove the document.

Original video online access authentication via CIRL: The player receives only random capacity addresses and does not receive station proof. The direct-link media forwards Range/ If-Range, HEAD and status information by stream; HLS master lists, sublists, fractions, initialization resources and keys URL are rewrited to the agent to resolve the relative path with the final list address. Each actual resource and each re-direction is re-supported according to a clear source range; HTTPS downgrades are denied across sources. The channel does not write Token to the media URL, download resume descriptions or cache indexes, and closes the agent when the player destroys, switchs the source or fails to initialize. The current individual HLS list cap 2 MiB, each broadcast session has a maximum of 16384 resources; there is no support for the additional player protocol DRM.

Straight-link download, HLS list/score/key download and online play of proxy common resources authentication tube lines. Streaming resources are based only on a clear HTTP,`expired.status` trigger to refresh and do not read the binary text judgement business code; failure configuration with text conditions does not trigger refreshing in this channel. The same rule is shared, GET/HEAD, which is refreshed and replayed at most once, and Range; POST is not automatically replayed. Dynamic signatures are still subject to rules that provide the logic of requests that can be reclaimed and cannot be stamped to the head of the media.

`logout` Configures remote exit requests. Exit first removes local certificates, corresponds to cookies and web-page sessions, cancels login/ refreshing back, and tries to exit at a remote end; failure suggests that remote sessions may not be revoked. Deleting rules also clean up evidence. Secure storage can resume sessions after restart.

## Old rules and export

The old `cookies` can still be imported and used for the old rules, and compatible fields are maintained with database codes. Cookie from the new web login is saved in an independent security session and no more is written in the rules. Use a visible withdrawal mark after exit to prevent the old preset Cookie from being automatically re-activated. The user-oriented rules export the default deletion of old `cookies`, so the shared file does not carry the old login; the internal database code graphically keeps the old fields to avoid a silent loss of the original account status. The new Token, the dynamic Cookie and the password that the user chooses to remember are not exported from the rules.

Do not record the original authentication response, request body, cookie, authentication or manual proof in the log. The authentication failed to indicate the use of the controlled information and did not show the original service-end text of the possible echo password/Token.

### Declares that login is required

`auth.requiredFor` is an optional string array. For example, limit search to:

```json
{"version": 1, "requiredFor": ["search"]}
```

Supports `discover` (discovery), `search` (search), `detail` (details), `chapter` (catalogue), `content` ( body text) and `all` (all). Multiple operations can be combined. The omission or empty arrays continue with old behaviour and will not be actively intercepted. Details are currently loaded through directory requests, so the directory requests meet both detail and chapter requests. Chapter `lock` does not add VIP to the presentation.

Configure simultaneously `auth.entries` Or old. `loginUrl` As an entry point for login. The old web page login can only be declared `auth.version`、`requiredFor` and optional `registration`, Cookie continues to be saved independently by the client. The client hints to update the rules when the login is requested but access is missing.

The client checks local login documents before the request; " go login" is shown when there is no proof, and " login" is shown when there is a clear lapse. When login is successful, return to the original page and try again, and cancel does not trigger a retry. Multisource searches only indicate the affected source, and other results continue to show. They will not be generic 403 or more VIP lock to assume login is invalid; configured `expired` The condition is still used to recognize the session as invalid.


### Unified web login to auth

The new rule no longer configures the top level `loginUrl`. The authentication code site uses the full Cookie session:

```json
{
  "version": 1,
  "requiredFor": ["search"],
  "entries": [{
    "id": "web", "type": "webview", "label": "网页登录",
    "url": "https://example.com/login",
    "origins": ["https://example.com"],
    "cookieMode": "all"
  }]
}
```

`cookieMode: "all"` and `extract` Cross-crowding; not filling in the actual Cookie. HTTPS Web-page jumps can be preserved; cross-sources or downgrades are not allowed to carry login sessions. Normal name is Cookie/ localStorage The withdrawal method remains the same.

Old `loginUrl` automatically classified as `auth.entries` at import, database reading and editing; non-empty `entries` has been given priority, and migration does not change its configuration or the Token storage range. Cookie can continue to be used directly on the page login in the old secure storage. The old rule presets Cookie 's first use to transfer secure storage, and internal compatible data is kept to prevent migration from being lost; exit tag priority is given and never enters the public export. The edit page shows only auth, no more independent login URL or Cookie input boxes.


### Public Default for Login Form API

`auth.entries[].fields[].defaultValue` is an optional string used only for initial prefilling of login forms for API:

```json
{"id":"password","type":"api","fields":[
  {"name":"username","label":"账号","defaultValue":"public-account"},
  {"name":"password","label":"密码","secret":true,"defaultValue":"public-password"}
]}
```

The above table segments in the portal still require the actual rules to be configured. The default account password is information that is publicly shared with the rules and is used only for shared accounts that the author intended to provide; `secret` hides only input boxes and does not encrypt the content of the rules. The client displays "a shared account provided by the source, modified by itself" and the user can modify or empty it, and must click on the login. It does not automatically log in, nor does it inject the default value into the web login.

Saved personal forms or memory switches set priority: the password is kept empty only when the account number is saved, and the shared password is not mixed; neither re-enter nor fill in the default value after the memory is closed. Neither changes, emptys, or changes in memory settings on the current page trigger refilling. Authors add or modify defaultValue do not invalidate existing personal forms or authentication documents. Default values are only available for UI use, and authentication services only submit the form values confirmed by this user.

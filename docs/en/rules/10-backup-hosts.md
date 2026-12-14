# Backup hosts (backupHosts)

Use only a mirror image of the same site that corresponds to the syntax of the path, the work ID, the chapter ID and the interface. A separate website with the same template but different data should still use different rules.

```json
{
  "host": "https://www.example.com",
  "backupHosts": ["https://mirror.example.net", "https://mirror.example.org"]
}
```

`backupHosts` can be omitted, up to 8. Fill in a full HTTP (S) source, excluding paths, parameters, clips, account codes; repeat domain names will be weighed and removed. HTTPS main station does not allow HTTP backup domain names. The edit page can be filled with a domain name for each line and a group is exported.

## AutoSelection

- When the request for inside the launch station is first launched, the main station and the backup domain name are issued with a light, unsupported detection of GET. Use the response paragraph only, without submitting a search, log-in or other form of business, and without saving the detection Cookie. The first person to return to normal response is selected, and the error state, identified validation space page is not a normal response.
- The same rule also requests to share an address. The current session uses a 10-minute slide cache and continues to request an extension; it is not repeated for each picture until it is idle for a long time, if the cache fails, or if it is retested on its own initiative. Re-select after re-enacting the application and set the reservation manually.
- Only connects/timeout/TLS malfunctions and 408, 502, 503, 504 can trigger a re-selection and a re-test for the unrequested body GET / HEAD. 401, 403, 404, 429, login/validation error, and resolution of blanks will not trigger a re-test.
- Public JSON/ Form POST A query can also be submitted once to the selected domain, but it will not be automatically replayed as a result of failure. It contains the account number, password, Token phrases, a non-transparent requester and other side-effects. The original address is retained by default and clearly authorized across the source; it is manually fixed and does not circumvent the authentication limit. `auth` The address of the statement is specified.
- The first page of the detection is not a validation of the business page: if the first page has failed (e.g. access requires log-in or authentication codes), the original address is retained to try the business request; the user can also manually fix the known domain name. The detection measures only the current response and does not guarantee a subsequent absorption rate or consistency of content.

## Address and certificate

Only the source in the main station/back-up list is requested to be rewritten, with the actual path, code, parameters and clips retained; the relative link continues to be analysed from the current baseUrl and the transfer layer is removed to the selected source. Third parties CDN, external API do not rewrite. In-station pictures and current resources remain on the same address; third parties directly accessed within the original page or resource URL do not expand this list.

Switches before the authentication is injected. Cookie, Autoration, Host and the declared authentication header are not forwarded from the original source; the authentication header is re-evaluated according to the actual objective `auth.inject.origins` and pathPrefix, and Cookie is kept according to the respective source. The backup domain name does not automatically enter the authentication trust range. Where a login state or sensitive parameter is in place, the automatic selection excludes other unauthorized sources and retains the original source; the sensitive request defaults to retain the original address. A manual selection of other sources that are not authorized may point back to the main station or refine the authentication configuration; an independent entry point from that source may be required. Manually fixed and does not circumvent this limitation. If the signature depends on the domain name, the author should verify the signature synonym of the actual target domain name and cannot rely on the replacement of Host.

## Manual Selection

In the “More” menus managed by the rules, rules with a backup domain name will appear as “wire selection”. Supporting automatic, fixed main station or fixed back-up domain name will show current usage lines and addresses, and can be retested in automatic mode. Fixed and then do not jump automatically. Protected rules continue to hide domain names and display only fixed line numbers: line 1 (main station), line 2 ... .

Manual settings are saved by rules and master domain name configuration, and rule JSON is not written back. The old fixed selection is not followed when the main domain name is changed.

## Default policy for authentication rules

`auth` (including compatible old login URL) rules are configured to use the main station by default, without detecting or automatically switching the back-up line. Users can still set the line manually in "line selection " ; the authentication certificate must meet the target's origins/ pathPrefix limit, and Cookie will not copy across the domain. The unconfigured auth rule maintains automatic merit selection.

Configure only when the user has confirmed the mirror sharing authentication system `auth.allowHostSwitch: true`And... `auth.inject[].origins` or WebView Login entrance. `origins` It clearly states the alternative sources allowed. Two are not necessary.`allowHostSwitch` is an optional boolean value, default false, does not extend the trust of orgins; the automated authentication request is still pending pathPrefix Limit. Change the old line cache and manual selection to fail and re-apply the default policy. Original login requests are still using the explicitly configured login address of the auth.

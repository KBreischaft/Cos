# DSD: full exit from Wix (site, domain, DNS, email billing) to GoDaddy

Prepared 2026-11-30. Domain: desertskydesignaz.com. Nothing has been changed anywhere.
Labels: **[measured]** seen in Kyle's own files or accounts. **[vendor]** read on the vendor's own page today. **[unverified]** not established; verified at execution before it is relied on.

## The call

Move DNS first, then the domain, then the site. Never the reverse.

Why: the registrar transfer is what puts email at risk. Wix says the domain's DNS settings move to the new host and business email stops until MX records are re-added [vendor]. GoDaddy says that if you build a DNS zone for a domain registered elsewhere and later transfer it in, "the zone file created during setup is applied automatically" [vendor]. So we build the full zone at GoDaddy first, point the name servers at it while the domain is still at Wix, prove mail and the site work, and only then transfer the registration. The transfer then changes nothing that anyone can see.

Bonus: once DNS is at GoDaddy, the new-site cutover is two record edits in GoDaddy. That retires the open Wix question about whether `www` can point outside Wix.

## What exists today

- New site: GoDaddy Managed WordPress Ultimate, bought 2026-11-25, staging and production proven, placeholder theme only. Build is in Phase 1 on the GT PC. [measured]
- Domain registered at Wix, expires 2027-08-15, Wix name servers. [measured]
- Wix account owner: Julie Lee, desertskydesignaz@gmail.com. Kyle signs in himself when needed; Julie holds the login. [measured]
- Records [measured 2026-11-26, Wix panel equals public lookups]: 3 A (Wix), `www` CNAME cdn3.wixdns.net, 5 Google MX, SPF TXT, google-site-verification TXT. No DKIM, DMARC or SRV.
- Email: Google Workspace Starter, sold and billed by Wix, 3 users (it@, julie@, kyle@). Kyle is Super Admin since 2026-11-26. [measured]
- Standing rule from Kyle: nothing at Wix is modified until he approves. This plan needs that rule lifted in stages (Gate 1 below).

## Your standing preference vs Wix's own limits

You want to be off Wix for everything. Wix's own pages confirm that is possible, with three irreversible or slow steps:
- Workspace billing can move from Wix to Google, but only through Wix Customer Care, it is irreversible, and the mailbox cannot be repurchased through Wix afterward. Cancelling a Wix site plan does not cancel Workspace. [vendor: Wix help]
- Domain transfer takes up to 7 days at Wix's end, and GoDaddy says 5 to 7 days. [vendor]
- A domain cannot transfer within 60 days of purchase, of a prior transfer, or of a registrant contact change. [vendor: Wix and GoDaddy] Do not edit registrant contact info at Wix before the transfer.

## Three ways to do the DNS and domain move (ranked)

| | Option | Cost | Effort | Risk |
|---|---|---|---|---|
| 1 | **DNS first, then transfer (recommended).** Build zone at GoDaddy DNS Hosting, flip name servers at Wix, verify, then transfer registration | Transfer fee plus ICANN fee, adds 1 year to term [vendor]. DNS hosting cost not stated by GoDaddy [unverified, checked at the Add DNS Hosting screen] | Medium, about 6 working touchpoints | Lowest. Email and site never lose their records. Each step has a rollback |
| 2 | **Transfer first, rebuild DNS after.** Start transfer, re-enter every record at GoDaddy when it lands | Same fees | Low | Highest. Email can stop for however long the gap is. Wix gives no way to track or speed the transfer once started [vendor] |
| 3 | **Hand it to a paid concierge** (GoDaddy Guides or a freelancer) | Unknown, quoted per job | Lowest for you, but they need Julie's Wix login and Workspace access | Medium. Third party holds credentials. Same sequence applies, so you pay for what this plan already does |

12-month math for the status-quo alternative (leave domain and DNS at Wix, only move the site): saves nothing on the domain, keeps two vendors, keeps a second login and renewal to track, and leaves DSD's domain at a registrar you are trying to leave. Not a plan, only a fallback if the transfer is blocked.

## Phases

### Phase 0. Inventory and gates (no changes at Wix beyond read-only)
1. Kyle lifts the "no export" rule for one item: the Wix DNS CSV export. Click path from Wix help read earlier: Domains, **Domain Actions** icon next to the domain, **Manage DNS Records**, **Export**, **Export as CSV**. [vendor, re-confirm on screen]
2. Inventory everything else living in the Wix account: site plan and renewal date, Wix forms and contacts, blog posts, photos and video, bookings or stores if any, Wix Analytics, connected Google Business Profile or Search Console links, any other domain or app subscription. Output: one table, owner, renewal date, export method.
3. Confirm the 60-day lock is clear: registration or transfer date and any registrant contact change in the last 60 days. [unverified until read from Wix domain details or WHOIS]
4. Confirm registrant contact email. The Wix transfer code is emailed there. [vendor] If it is Julie's Gmail, Julie or Kyle (signed in as Julie's account, view only) must be able to open it.
5. Price check, both sides, before any approval: GoDaddy transfer price plus ICANN fee; what Wix charges for Workspace today vs Google direct. Shown to Kyle as total dollars and 12-month difference.

**Gate 1 (Kyle):** approve Phases 1 to 3 (these touch Wix only for billing request, name servers, and export).

### Phase 1. Workspace billing: Wix to Google direct (can start now, independent of the domain)
Why first: lead time at Wix Customer Care is unknown, and it is the only step with no DNS dependency.
1. Confirm Kyle's Super Admin access still works in Google Admin. [measured 2026-11-26]
2. Contact Wix Customer Care to request transfer of the Workspace subscription to Google. Wix's own FAQ says to contact Customer Care. [vendor] A community reply adds: turn off auto-renewal first, have Admin console access ready, and supply billing details when asked. [unverified, single community source] Account owner is Julie, so Wix may need Julie to authorize. Julie, or Kyle with Julie present, makes the contact.
3. Do not cancel the Workspace subscription at Wix. Cancelling expires mailboxes at period end; transfer is the path.
4. Expect an email link to a Google page for billing details. [unverified, community source] Add the payment card promptly; one user reports a 7 day window. [unverified]
5. Fallback path if Wix Care stalls: Google Admin, **Account**, **Reseller management**, **Subscriptions from resellers**, **Transfer**, **Transfer to Google**. [vendor: Google] Wix's own pages point to Customer Care instead, so treat this as secondary.
6. Test: send mail to and from all 3 mailboxes before and after. Confirm users, Drive and Gmail data intact.

Rollback: none after transfer (irreversible [vendor]). That is why the test and the price check come first.

### Phase 2. Build the DNS zone at GoDaddy (Wix untouched)
1. GoDaddy Domain Portfolio, side menu **DNS Hosting**, **Add DNS Hosting**, enter desertskydesignaz.com, **Add**. GoDaddy then shows its pair of name servers. [vendor]
2. Copy these records by hand (GoDaddy's page does not mention import): 5 Google MX at priorities 10, 20, 30, 40, 50 (`aspmx.l.google.com`, `alt1` to `alt4.aspmx.l.google.com`); SPF TXT `v=spf1 include:_spf.google.com ~all`; the google-site-verification TXT; A records and `www` kept at the **current Wix values** so the live Wix site keeps working until cutover. Values come from the Phase 0 CSV, not from this document.
3. Prove the zone before using it: query GoDaddy's name servers directly for every record and diff against the Wix CSV. Zero differences required.
4. GoDaddy warns the zone does nothing until name servers change. [vendor]

### Phase 3. Flip name servers at Wix to GoDaddy
1. Wix: change name servers on the domain to GoDaddy's pair. Wix confirms name server changes are the supported alternative to transferring. [vendor] Exact click path is read from the Wix screen. [unverified]
2. Wait for propagation. GoDaddy says most changes take under an hour, up to 48 hours globally. [vendor]
3. Test, same day and 24 hours later: inbound and outbound mail on all 3 mailboxes, the current Wix site loads on `desertskydesignaz.com` and `www`, MX lookup returns all 5.
4. Open check: confirm Wix-managed Workspace does not depend on Wix DNS for anything beyond MX, SPF and verification. [unverified; the earlier session flagged this as riskier than first thought]. The Phase 2 diff and the test in step 3 settle it. If mail fails, rollback below.

Rollback: set name servers back to the Wix pair (shown in Wix's DNS panel today: ns12.wixdns.net, ns13.wixdns.net [measured]). Wix zone is untouched, so mail and site return as soon as propagation does.

### Phase 4. Transfer the registration Wix to GoDaddy
1. Wix: turn off Private Registration so transfer emails are not missed. [vendor] Do not edit contact info.
2. Wix: **Domains**, **Domain Actions** icon, **Transfer away from Wix**, **Transfer Domain**, **I Still Want to Transfer**. Wix emails the EPP code to the registrant email. Domain must be unlocked first. [vendor]
3. GoDaddy transfers page: search the domain, confirm unlock shows green (**Refresh Status**), enter the code, **Continue**, choose **Add Protection** or **No Thanks**, complete checkout. Payment is Kyle's step. [vendor]
4. Wait 5 to 7 days. [vendor] Watch for GoDaddy and Wix emails needing approval. Check status in GoDaddy and with Whois.
5. After it lands: confirm the Phase 2 zone is intact and name servers are GoDaddy's. Re-run the mail and site tests. Set auto-renew and domain lock. Turn on domain privacy at GoDaddy if desired.

Rollback: if the transfer is rejected or fails, nothing changed publicly; DNS is already at GoDaddy. Fix the cause (lock, code, contact email) and resubmit.

### Phase 5. Site cutover to the new GoDaddy WordPress site
Run after the new site is built and Kyle approves (the existing pre-launch list covers content, redirects and the robots check). Do not overlap this with the day name servers flip or the day the transfer completes.
1. Connect the domain to the GoDaddy site; get the target IP or hostname GoDaddy shows. [unverified until the site is connected]
2. In GoDaddy DNS, replace the 3 Wix A records and the `www` CNAME. Nothing else changes. MX, SPF, verification stay.
3. Tests: HTTPS and certificate, apex and `www`, all old-URL redirects, form to branded reply and text alert, cache re-test on the real domain, blog_public and robots on the real domain, mail round trip.
4. DKIM and DMARC at launch, per Kyle's 2026-11-26 decision: generate the DKIM key in Google Admin (Kyle's Super Admin sign-in), add the TXT record at GoDaddy, start DMARC in monitor mode, confirm Google shows DKIM authenticating.

Rollback: restore the old A values and `cdn3.wixdns.net` in GoDaddy DNS. Keep the Wix site plan alive until Phase 6 for exactly this reason.

### Phase 6. Wix wind-down
1. Hold 14 days after cutover with no incident (Kyle can shorten).
2. Final export of anything from the Phase 0 inventory: forms and contacts, blog, media.
3. Turn off auto-renewal, then cancel the site plan. Refund of 14 days applies only to a first-time purchase, not a renewal; otherwise the plan runs to its end date. [vendor: Wix help]
4. Cancel any other Wix subscription found in Phase 0. Cancelling a site plan does not cancel domains, business email or apps. [vendor]
5. Confirm the domain no longer appears in the Wix account and Workspace shows Google as the billing owner.
6. Julie decides whether to close or keep the Wix account; Kyle needs nothing from it.

## Who does what

Claude: all research, price checks, record diffs, test matrices, click paths, drafting the Wix Care and GoDaddy messages, running every test, updating the status file.
Kyle: Gate 1 and the cutover approval, GoDaddy payment, any password, 2FA code or "Confirm access" prompt, accepting terms.
Julie: Wix login or presence for Wix Care authorization, access to the registrant email, Workspace payment card if Kyle does not hold it, final decision on closing the Wix account.

Execution constraint: this planning session has no browser into Wix or GoDaddy. Execution belongs in the Claude session on the GT PC, which has the connected Chrome and the DSD working folder. Kickoff prompt for it is in the appendix.

## Timeline (calendar days from Gate 1)

- Day 0 to 1: Phase 0 inventory, export, price check. Phase 1 request opened.
- Day 1 to 2: Phase 2 zone built and diffed.
- Day 2 to 4: Phase 3 name servers flipped and tested (24 hour re-test).
- Day 4 to 11: Phase 4 transfer (5 to 7 days).
- Phase 5: when the site is approved; target after Day 11 unless ready sooner, never within 24 hours of a Phase 3 or Phase 4 event.
- Phase 6: 14 days after Phase 5.
- Phase 1 runs in parallel with all of the above at Wix Care's pace.

## Test matrix (repeated after Phases 1, 3, 4, 5)

1. MX lookup returns all 5 Google records.
2. Send from kyle@, julie@, it@ to an outside inbox and back; all arrive in inbox, not spam.
3. `desertskydesignaz.com` and `www` load over HTTPS with a valid certificate.
4. SPF TXT and google-site-verification TXT present.
5. Google Admin shows domain verified and Workspace active, billing owner as expected.
6. After Phase 5: DKIM authenticating, DMARC record present, form submission end to end.

## Open items

1. Registration date and last contact change (60-day lock). Phase 0.
2. GoDaddy DNS hosting cost for an outside domain and the exact transfer total. Phase 0.
3. Wix Workspace price today vs Google direct. Phase 0.
4. Exact Wix screens for name server change and the Care contact path. Read on screen.
5. Whether Wix Care needs Julie directly. Julie asked at Phase 1 start.
6. Anything else living in the Wix account. Phase 0 inventory.

## Sources

- [Wix: Transferring Your Wix Domain Away from Wix](https://support.wix.com/en/article/transferring-your-wix-domain-away-from-wix-2477749)
- [GoDaddy: Transfer my domain to GoDaddy](https://www.godaddy.com/help/transfer-my-domain-to-godaddy-1592)
- [GoDaddy: Add domains to DNS hosting](https://godaddy.com/help/manage-dns-zone-files-for-your-domain-registered-at-another-company-4041)
- [Wix: Google Workspace FAQs](https://support.wix.com/en/article/google-workspace-faqs)
- [Wix: Canceling Your Business Email Renewal](https://support.wix.com/en/article/canceling-your-google-workspace-formerly-g-suite-mailbox-renewal)
- [Google: Transfer subscriptions between Google and resellers](https://knowledge.workspace.google.com/admin/billing/transfer-subscriptions-between-google-and-resellers)
- [Wix Studio forum: switching Workspace billing from Wix to Google](https://forum.wixstudio.com/t/how-can-i-switch-my-google-workspace-billing-from-wix-reseller-to-direct-google-billing-without-losing-data/74612) (community, single source)
- [Wix: Canceling a Premium or Studio Plan](https://support.wix.com/en/article/canceling-a-wix-premium-plan)
- [Wix: Requesting a Refund for a Premium or Studio Plan](https://support.wix.com/en/article/requesting-a-refund-for-a-premium-plan)
- Kyle's DSD files in Dropbox: `project_dsd_website_rebuild.md`, `DSD-Phase-0-Setup-List.md`, `HANDOVER-TO-GT-PC.md`

## Appendix: kickoff prompt for the GT PC session

> Read `HANDOVER-TO-GT-PC.md`, `phase0\PHASE-0-STATUS.md` and `DSD-Wix-Exit-Plan.md`. Kyle wants desertskydesignaz.com fully off Wix: domain, DNS and Google Workspace billing, in the order Phase 0 to 6 of the plan. Wix stays read-only until Kyle says "Gate 1 approved". Start Phase 0: inventory, price checks, 60-day lock check, registrant email. Report findings in one message, then wait for Gate 1. Never type passwords or codes; Kyle makes sign-in, payment, terms and account-choosing clicks. Test every phase with the test matrix and show real output before saying done. Update PHASE-0-STATUS.md after each phase.

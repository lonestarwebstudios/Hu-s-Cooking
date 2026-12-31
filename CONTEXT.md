# Hu's Cooking website: context and pipeline

First pass built 2026-12-30 by Lonestar Web Studios as a design preview for the owner.
Preview: https://lonestarwebstudios.github.io/Hu-s-Cooking/

## The business

| Fact | Value | Source |
|---|---|---|
| Name | Hu's Cooking (老胡家) | Logo, huscooking.com |
| Address | 2502 W. Holcombe Blvd., Houston, TX 77030 | huscooking.com, Google |
| Phone | (713) 660-0020 | huscooking.com, Google |
| Email | txhuscooking@gmail.com | huscooking.com Hours & Location |
| Hours | Daily 11am-3pm, then 5pm-9pm Sun-Tue and 5pm-10pm Wed-Sat | huscooking.com; matches Google and online ordering |
| Food | Sichuan and Taiwanese | Menu, diner reviews |
| Google rating | 4.6 from 1,349 reviews (2026-12-30) | Google Maps |
| Pickup ordering and gift cards | https://huscooking.kwickmenu.com/ | Old site header |
| Delivery | Uber Eats (order.store link), Grubhub (huscooking.dine.online) | Old site header |
| Social | Instagram @hus.cooking, Facebook txhuscooking, Yelp hus-cooking-houston-2 | Old site header |
| Press | Houstonia 2019 and 2021 mentions | Quoted from the old Reviews page; not checked against Houstonia |

## Old website (huscooking.com, Wix)

Pages: Home, Menu, Catering (`/menus-1`), Reviews, Hours & Location, About.
What the new design changes:

- The dine-in menus are three PDFs. The new page has them as searchable text with prices and spice ratings.
- The home page is mostly banner images. The new page leads with food, open/closed status and ordering.
- Ordering, calling and directions are one tap away on a phone.

Menu files used:

- All-day menu, "Sept. 2026 Edition": `/_files/ugd/e6825a_71932ec964434e8eaa2affcd747f2f73.pdf`
- Lunch special: `/_files/ugd/e6825a_a97dfc69b5e64af182eb1e35c434b8f1.pdf`
- Wine, beer, drinks, dessert: `/_files/ugd/e6825a_c9c28b4417e2453fb92ef55278afa4a4.pdf`

## To confirm with the owner before launch

1. Closing time. The lunch PDF says 11pm Wed-Sat; the website, Google and online ordering say 10pm. The preview uses 10pm.
2. Lunch price ($13.99) and items. The lunch PDF carries no date.
3. Spice ratings differ for some dishes between the lunch and all-day menus (for example General Tso's Chicken and Kung Pao Chicken). The preview copies each menu as printed.
4. Catering prices and the $150 minimum, and whether the catering order builder's starting spread (one appetizer serving per guest, one main and one rice or noodle tray per 7 guests) matches how much the kitchen would advise. Also which address catering requests should go to.
5. Permission to use the photos, logo and reviews. Better photos of the dining room and storefront would help.
6. Which dishes appear in the dry pot and sizzling beef photos (described generically), and that the eggplant photo is Eggplants in Garlic Sauce and the duck photo is the Sweet-Skinned Duck (inferred from the food; the other captions match a printed or online-ordering label).
7. Reservations. Google shows "Reserve a table"; the old site does not mention it, so the preview leaves it out.
8. Whether to keep the Houstonia lines, with links to the articles.

## Design

- Subject: a neighborhood Sichuan and Taiwanese restaurant near the Texas Medical Center.
- Colour: seal red `#d51f26`, chili oil `#8c1015`, wok black `#17100f`, white, mist `#f4f2f1`, and leaf green `#3f6b2c` for the numbing marker only.
- Type: Bricolage Grotesque (headings), Figtree (text), Noto Serif SC subset (Chinese). All SIL Open Font License.
- Signature element: a "How spicy do you like it?" picker built from the menu's own chili ratings. Its four photos are square crops centred on each plate.
- Page order: opening photo, six dish photos ("Start with these") that jump to the dish in the menu, spice picker, menu, lunch, catering, reviews, visit.
- Catering order builder (the main thing to sell): headcount to starting order, +/- on every tray, running total and price per person, $150 minimum bar, then "Email this order" or "Copy". It only writes an email on the visitor's device; nothing is stored or sent by the site. A paid version could send orders through a form service and add dates and deposits.
- Motion: opening photo settle, spice plate turn, dishes arriving after a tap, photo growing from its thumbnail, order total counting, and a today's-hours line with a moving marker. All off when the visitor has reduced motion set.
- Menu: category list beside the dishes on desktop, sticky category bar on phones, "Next" button at the end of each category, photos on some dishes that open larger.
- References: the old site, the Lonestar HotSpot Cajun demo (order, menu, reviews, hours, mobile action bar), and common advice from 2026 restaurant-site roundups to put ordering first.

## Files

| Path | What it is |
|---|---|
| `data/menu.py` | All dishes, prices, lunch and catering. Edit this for menu changes. |
| `template.html` | Page layout and fixed copy |
| `build.py` | Writes `index.html` from the two files above |
| `styles.css`, `script.js` | Look and behaviour (menu search, spice filter, open-now status) |
| `assets/` | Photos, logo, fonts |

Build and preview:

```
python3 build.py
python3 -m http.server 8000
```

GitHub Pages serves the root of `main`, so pushing publishes. Do not edit `index.html` by hand.

Hours are written in three places: the `template.html` table and `script.js` (open-now rule), and the lunch text. Dish photos, the six cards and the spice picker dishes are set by name at the bottom of `data/menu.py` (`PHOTOS`, `START`, `SPICE`); their prices come from `MENU`.

Dish photos come from the old site and the online ordering system. The ordering system's full-size picture numbers often do not match their labels, so check each photo by eye against the labelled thumbnail on the ordering page before using it.

A new Chinese character needs the `hu-zh.woff2` subset regenerated (Google Fonts `text=` request); otherwise it falls back to a system font.

## Pipeline for the next client demo

0. **Set up.** Number the local project folder in order (`1_Hu's Cooking`, `2_...`). Pushing needs a GitHub account with write access to the client repo.
1. **Collect.** Current site (all pages, menu PDFs, photos), Google Maps listing (rating, hours, reviews) and the ordering system.
2. **Fact sheet.** Record each fact with its source. List conflicts. Leave out what cannot be sourced; never invent prices, hours, reviews or awards.
3. **Design plan.** Pick the one thing about this business to build the page around. Palette and type come from the business, not from the last demo.
4. **Build.** Static HTML, CSS and JS, content separated from layout, mobile first.
5. **Check.** Compare every price with its source. View desktop and phone widths, test each control, and read the console.
6. **Publish.** Push to a client repo under `lonestarwebstudios` with GitHub Pages. Keep the "design preview" banner and `noindex` until the owner approves.
7. **Send.** Email the owner the preview link and the list of items to confirm.

## At launch (after approval)

Remove the preview banner, footer note and `noindex`; point the domain at the new host; update the Open Graph URLs; add Restaurant structured data; and set up redirects from the old page paths.

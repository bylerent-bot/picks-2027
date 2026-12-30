"""Builds index.html from TABLE and PICKS below. Edit the words here, then run: python3 build.py"""
import html, json
E = html.escape
C = json.load(open("credits.json"))
URL = "https://bylerent-bot.github.io/picks-2027/"
AIR = "https://www.airbnb.com/rooms/{}?check_in=2027-02-20&check_out=2027-02-27&adults=8&children=2"
def a(t, u): return f'<a href="{E(u)}" target="_blank" rel="noopener">{E(t)}</a>'
def fly(city, o, d, day): return a(city, f"https://www.google.com/travel/flights?q=Flights%20from%20{o}%20to%20{d}%20on%202027-02-{day}%20through%202027-02-27&curr=USD")
COLS = [("Snow", "park-city", "Park City"), ("Beach", "san-diego", "San Diego"), ("Culture", "sitges", "Sitges")]
TABLE = [
 ("House and flights for ten", ["$14,500", "$8,800", "$12,300"]),
 ("House", ["6 bedrooms, 2.5 baths", "6 bedrooms, 5.5 baths", "6 bedrooms, 4 baths"]),
 ("Total with the upgraded house", ["$22,900", "$17,800", "$17,100"]),
 ("Upgraded house", ["6 bedrooms, 6.5 baths", "7 bedrooms, 9 baths", "7 bedrooms, 7 baths"]),
 ("From Norfolk, one stop", ["7¼ hours", "8½ hours", "12 hours"]),
 ("Rental car", ["Not needed", "Not needed", "Not needed"]),
 ("Average high and low", ["31° and 14°", "65° and 48°", "60° and 44°"]),
]
# id, kind, name, line, hero, alt, facts, days, photos, watch
PICKS = [
 ("park-city", "Snow", "Park City, Utah", "An old mining town with a ski lift off Main Street.", "pc_hero", "Park City at dusk with lit ski runs", [
  ("House", a("Old Town house", AIR.format("1006612548097962631")) + ", hot tub, 4 short blocks to the slopes, $10,478. Free to cancel for 24 hours, partial refund before February 13."),
  ("Upgrade", a("Larger Old Town house", AIR.format("40494052")) + ", 6 bedrooms, 6.5 baths, hot tub, steam showers, near the top of Main Street, $18,939. No refund after 24 hours."),
  ("Flights", fly("Norfolk", "ORF", "SLC", 20) + " $419, " + fly("Richmond", "RIC", "SLC", 20) + " $381, " + fly("Austin", "AUS", "SLC", 20) + " $297 nonstop"),
  ("Around", "35 to 45 minutes from the Salt Lake City airport. Walk or take the bus in town, and book a van for Midway."),
  ("Skiing", a("$209 a day", "https://www.parkcitymountain.com/plan-your-trip/lift-access/tickets.aspx") + " for adults, if bought by January 26"),
  ("Kids", a("Day camp", "https://www.deervalley.com/things-to-do/activities/childrens-center") + ", 2 months to 12 years, $215 to $230"),
 ], [
  ("Sat", "Arrive, dinner on Main Street"),
  ("Sun", "Town museum, " + a("mountain coaster", "https://www.parkcitymountain.com/explore-the-resort/activities/winter-activities/alpine-coaster-winter.aspx") + ", gondola"),
  ("Mon", "Ski day, with day camp for the kids"),
  ("Tue", a("Snow tubing", "https://utaholympiclegacy.org/activity/winter-tubing/") + " and a swim in a " + a("warm crater", "https://homesteadmidwayutah.com/adventures/crater/") + " in Midway"),
  ("Wed", a("Utah Olympic Park", "https://utaholympiclegacy.org/") + " and its bobsled run, or ski"),
  ("Thu", "Ski day, then a " + a("sleigh ride and dinner", "https://www.snowedinnsleigh.com/")),
  ("Fri", "Salt Lake City, or one more ski day"),
 ], [("pc_ride", "Park City Mountain", "https://www.parkcitymountain.com/"), ("pc_main", "Main Street", "https://www.visitparkcity.com/things-to-do/"), ("pc_uop", "Utah Olympic Park", "https://utaholympiclegacy.org/"), ("pc_midway", "Midway", "https://en.wikipedia.org/wiki/Midway,_Utah")],
  "2.5 baths for ten people. The town is at about 7,000 feet. Lift tickets are extra."),
 ("san-diego", "Beach", "San Diego, California", "A three-story house in Mission Beach, steps from the sand.", "sd_hero", "The Mission Beach boardwalk", [
  ("House", a("Beach house", AIR.format("840637606444024898")) + ", roof terrace, patio with a grill, bunk room for the kids, $5,875. Free to cancel before January 21."),
  ("Upgrade", a("Oceanfront house", AIR.format("595018955664047009")) + " on the boardwalk, 7 bedrooms, 9 baths, rooftop hot tub, 10 minutes on foot from Belmont Park, $14,864. Free to cancel before February 15. The top floor is reached by an outdoor staircase."),
  ("Flights", fly("Norfolk", "ORF", "SAN", 20) + " $279, " + fly("Richmond", "RIC", "SAN", 20) + " $381, " + fly("Austin", "AUS", "SAN", 20) + " $175 nonstop"),
  ("Around", "7 miles from the airport. The beach, boardwalk and Belmont Park are on foot. Take rides to everything else."),
  ("Water", a("Surf lessons", "https://www.sandiegosurfingschool.com/pages/surf-lesson/") + ", $98 for 90 minutes. The ocean is about 60°, so wetsuits."),
  ("Kids", a("San Diego Zoo", "https://zoo.sandiegozoo.org/") + ", $78, ages 3 to 11 $68"),
 ], [
  ("Sat", "Arrive, sunset from the roof"),
  ("Sun", "Beach, boardwalk and the wooden roller coaster at " + a("Belmont Park", "https://www.belmontpark.com/")),
  ("Mon", "Surf lesson, then the bay"),
  ("Tue", "San Diego Zoo"),
  ("Wed", a("Gray whale cruise", "https://sdwhalewatch.com/our-trips/whale-watching-san-diego/") + " from Mission Bay, $63, ages 3 to 17 $58, half price for kids on Wednesdays"),
  ("Thu", "Golf, or " + a("tandem paragliding", "https://www.flytorrey.com/tandem-flights/") + " for $200, weather permitting, both at Torrey Pines"),
  ("Fri", a("USS Midway", "https://www.midway.org/visit/buy-tickets") + " aircraft carrier, $39, ages 4 to 12 $29, 3 and under free"),
 ], [("sd_park", "Belmont Park", "https://www.belmontpark.com/"), ("sd_zoo", "San Diego Zoo", "https://zoo.sandiegozoo.org/"), ("sd_midway", "USS Midway", "https://www.midway.org/"), ("sd_cliff", "Torrey Pines", "https://www.flytorrey.com/tandem-flights/")],
  "A strong El Niño this winter makes rain more likely. In past El Niño years, about 3 of the 9 days were wet. The house is under the airport flight path."),
 ("sitges", "Culture", "Sitges and Barcelona, Spain", "An Old Town house in a seaside town, with Barcelona up the coast.", "sg_hero", "Sitges and its church above the beach", [
  ("House", a("Casa 1801", AIR.format("1499136743861464874")) + ", a historic townhouse with a roof terrace and patio, 5 minutes on foot from the beach, $3,706. Free to cancel before January 21."),
  ("Upgrade", a("Villa de los Leones", AIR.format("52259115")) + ", a 1920s villa with a garden and pool, 7 bedrooms, 7 baths, 2 minutes from the beach and about 17 from the Old Town church, $8,497. Free to cancel for 24 hours, partial refund before February 13. The pool has no gate."),
  ("City", a("Barcelona apartment", AIR.format("23694336")) + " with a view of Gaudí's La Pedrera, 6 bedrooms, 6 baths, elevator, $7,077. Free to cancel before January 21. The listing shows no smoke or carbon monoxide alarm."),
  ("Flights", fly("Norfolk", "ORF", "BCN", 19) + " $854, " + fly("Richmond", "RIC", "BCN", 19) + " $874, " + fly("Austin", "AUS", "BCN", 19) + " $879, all one stop, leaving Friday"),
  ("Around", "35 minutes from the Barcelona airport. The Old Town and beach are on foot. Barcelona is about 40 minutes by train, around $5."),
  ("Tickets", a("Sagrada Família", "https://sagradafamilia.org/en/tickets-individuals") + " $28. " + a("Park Güell", "https://parkguell.barcelona/en/planning-your-visit/prices-and-times") + " $19, ages 7 to 12 $14, 6 and under free. Reserve both."),
  ("Kids", a("Barcelona Aquarium", "https://www.aquariumbcn.com/en/") + ", $32, ages 5 to 10 $24, ages 3 and 4 $16"),
 ], [
  ("Sat", "Arrive, lunch on the seafront"),
  ("Sun", "Old Town, the beach and the " + a("Maricel Palace", "https://museusdesitges.cat/en/schedule")),
  ("Mon", "Gaudí's Barcelona, the Sagrada Família and Park Güell"),
  ("Tue", a("Golf by the sea", "https://golfterramar.com/en/rates/") + ", or a free day in town"),
  ("Wed", a("Montserrat", "https://tickets.montserratvisita.com/en") + ", a mountain monastery with a rack railway and a " + a("boys' choir", "https://www.escolania.cat/en/when-do-we-sing/")),
  ("Thu", "Barcelona's Gothic Quarter and the aquarium"),
  ("Fri", a("Codorníu", "https://www.codorniu.com/en/visits/heritage-tour") + " sparkling wine cellars, with a small train through them"),
 ], [("sg_sagrada", "Sagrada Família", "https://sagradafamilia.org/en/tickets-individuals"), ("sg_guell", "Park Güell", "https://parkguell.barcelona/en/planning-your-visit/prices-and-times"), ("sg_abbey", "Montserrat", "https://tickets.montserratvisita.com/en"), ("sg_town", "Sitges", "https://bylerent-bot.github.io/sitges-2027/")],
  "Too cold to swim. The trains often run late, so book a van with a driver for Barcelona, Montserrat and the winery. That isn't in the total."),
]
head = "".join(f'<th scope="col"><span>{k}</span><a href="#{i}">{n}</a></th>' for k, i, n in COLS)
rows = "".join(f'<tr class="k"><th colspan="3" scope="rowgroup">{E(k)}</th></tr><tr>' + "".join(f"<td>{E(x)}</td>" for x in v) + "</tr>" for k, v in TABLE)
secs = "".join(f'''<section id="{i}"><img src="img/{h}.jpg" alt="{E(al)}" width="960" height="640"><p class="kind">{k}</p><h2>{E(n)}</h2><p>{E(l)}</p>
<dl>{"".join(f"<div><dt>{x}</dt><dd>{y}</dd></div>" for x, y in f)}</dl>
<h3>The week</h3><dl class="week">{"".join(f"<div><dt>{x}</dt><dd>{y}</dd></div>" for x, y in d)}</dl>
<div class="shots">{"".join(f'<a class="shot" href="{E(u)}" target="_blank" rel="noopener"><img src="img/{p}.jpg" alt="{E(t)}" width="600" height="400"><span>{E(t)}</span></a>' for p, t, u in ph)}</div>
<p class="watch"><b>Consider</b> {E(w)}</p></section>''' for i, k, n, l, h, al, f, d, ph, w in PICKS)
used = [p for x in PICKS for p in [x[4]] + [y[0] for y in x[8]]]
cred = "".join(f"<li>{a(C[k]['by'], C[k]['page'])}, {E(C[k]['lic'])}</li>" for k in used)
page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Snow, beach or culture, February 2027</title>
<meta property="og:title" content="Snow, beach or culture"><meta property="og:description" content="Park City, San Diego or Sitges and Barcelona, February 2027"><meta property="og:image" content="{URL}img/share.jpg"><meta property="og:url" content="{URL}"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image">
<style>
:root{{--ink:#1d2a30;--soft:#586870;--line:#d5dcdf;--red:#94402f;--bg:#f5f7f7}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.45 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;-webkit-text-size-adjust:100%}}
main{{max-width:760px;margin:0 auto;padding:28px 20px 40px}}a{{color:var(--red)}}p{{margin:0;color:var(--soft)}}
h1{{font-size:clamp(30px,8vw,44px);line-height:1.08;letter-spacing:-.02em;margin:0 0 6px}}
table{{width:100%;border-collapse:collapse;table-layout:fixed;margin:22px 0 8px;font-variant-numeric:tabular-nums}}
thead th{{text-align:left;padding:0 6px 10px 0;font-size:18px;line-height:1.25}}thead span{{display:block;font-weight:400;font-size:14px;color:var(--soft)}}td{{padding:1px 8px 11px 0;font-weight:600;line-height:1.3;vertical-align:top;border-bottom:1px solid var(--line)}}
.k th{{text-align:left;font-weight:400;font-size:14px;color:var(--soft);padding:10px 0 0}}
section{{padding:34px 0 28px;border-bottom:1px solid var(--line)}}img{{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;border-radius:8px}}
.kind{{color:var(--red);font-weight:600;margin-top:14px}}h2{{font-size:28px;line-height:1.15;margin:0 0 3px}}h3{{font-size:19px;margin:22px 0 0}}
dl{{margin:14px 0 0;border-top:1px solid var(--line)}}dl div{{display:grid;grid-template-columns:78px 1fr;padding:10px 0;border-bottom:1px solid var(--line)}}dt{{color:var(--soft)}}dd{{margin:0}}
.week{{margin-top:8px}}.week div{{grid-template-columns:52px 1fr;padding:8px 0}}.week dt{{color:var(--red);font-weight:600}}
.shots{{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:16px}}.shot{{font-weight:600;font-size:15px;line-height:1.25;text-decoration:none}}.shot span{{display:block;padding:7px 0 2px;text-decoration:underline;text-underline-offset:3px}}
.watch{{margin-top:14px}}.watch b{{color:var(--ink)}}
a:focus-visible{{outline:3px solid var(--ink);outline-offset:3px}}details{{padding-top:22px;font-size:14px;color:var(--soft)}}summary{{cursor:pointer;padding:6px 0}}ul{{padding-left:18px}}.note{{font-size:14px;padding-top:20px}}
</style></head><body><main>
<h1>Snow, beach or culture</h1><p>One pick for each, February 19 to 27, 2027. Nothing is booked yet.</p>
<table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>
{secs}<p class="note">Houses and flights checked December 30, 2026. Totals leave out food, local rides, lift tickets and other tickets. Activity prices are the latest found and may change by February.</p>
<details><summary>Photo credits</summary><p>Photos are cropped to fit, and some were taken in warmer months.</p><ul>{cred}</ul></details></main></body></html>'''
open("index.html", "w").write(page)

# Price of a Night: Airbnb prices in Seattle

A Tableau dashboard that shows how the price of a short stay changes with the number of bedrooms, the zipcode and the week of the year. It covers Seattle zipcodes and calendar dates in 2016.

![The dashboard: price by bedrooms, price by zipcode, a map and weekly prices](Dashboard%201.png)

## What it shows

**Price rises with every bedroom, but the top figure rests on five listings.**

| Bedrooms | Average price per night | Listings |
| ---: | ---: | ---: |
| 1 | 96.2 | 1,811 |
| 2 | 175.4 | 483 |
| 3 | 249.7 | 206 |
| 4 | 315.4 | 55 |
| 5 | 450.0 | 20 |
| 6 | 584.8 | 5 |

The six-bedroom prices are 461, 490, 550, 673 and 750. Without the dearest one the average falls to 543.5.

**Location matters too.** Among the zipcodes labelled on the map, the average runs from 64.7 in 98125 to 171.1 in 98119. The tallest bar in the zipcode chart is a little over 200.

**The weekly line climbs early, then levels off.** It starts near 1 million in the first full week of January, reaches about 2 million by June and stays close to that for the rest of the year. It is titled "Revenue for Year", but it is not money earned. See the limits below.

## Open it

1. Download `Real Estate Market Analysis Dashboard.twbx`.
2. Open it in [Tableau](https://www.tableau.com/) 2024.2 or later. The workbook was last saved with 2024.2.

The data is packed inside the workbook, so the charts do not need another file. The original Excel file is not in this repo, so "Refresh Extract" will not work.

No Tableau? The picture above shows the full dashboard, and the PowerPoint file has the same view with the other half of the listing counts.

## Check the numbers

This needs Python 3 and nothing else. It recomputes the six-bedroom row from the exported CSV:

```
python scripts/check_numbers.py
python -m unittest discover -s tests
```

The other rows are read from the dashboard pictures. Their raw data is only in the workbook, in Tableau's own format, and this script does not read it.

## Files

| File | What it is |
| --- | --- |
| `Real Estate Market Analysis Dashboard.twbx` | The workbook, with its data |
| `Dashboard 1.png` | Picture of the dashboard |
| `AirBnB Full Project.pptx` | The dashboard exported to PowerPoint, as a picture |
| `Sheet 4_Full Data_data.csv` | Rows behind the six-bedroom bar: five listings, each repeated for 365 days |
| `scripts/`, `tests/` | The number check |

## Where the data comes from

The workbook was built on an Excel file called "Tableau Full Project", with a `Listings` sheet and a `Calendar` sheet, joined on the listing id. The columns and zipcodes look like the public Seattle Airbnb open data, but the workbook does not name its source. Map tiles are from Mapbox and OpenStreetMap.

## Limits

- "Revenue for Year" adds up the asking prices in the calendar. No filter or calculation separates booked nights from open ones, so it cannot show income or demand.
- Prices are what hosts ask, not what guests paid.
- Listings with no bedroom count or with 0 bedrooms, such as studios, are left out of the bedroom chart.
- The zipcode chart does not show how many listings are behind each average, and it does not adjust for size. A dear zipcode may just have bigger homes.
- An average can be pulled up by a few expensive listings.
- This is one city in 2016. It says nothing about prices today.

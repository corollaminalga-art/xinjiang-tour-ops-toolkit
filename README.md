# Xinjiang Tour Ops Toolkit

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3](https://img.shields.io/badge/python-3.x-blue.svg)](https://www.python.org/)
[![GitHub release](https://img.shields.io/github/v/release/corollaminalga-art/xinjiang-tour-ops-toolkit)](https://github.com/corollaminalga-art/xinjiang-tour-ops-toolkit/releases)

A free, open-source toolkit for small tour operators and ground handlers working in Xinjiang, China. It covers the three chores that come up on almost every group tour: estimating drive time between stops, settling the group-tour accounts, and reminding guests about tomorrow's plan.

Maintained by Wei Zhang (老兵阿伟), who has 20 years of Xinjiang tour ground-handling experience and works from bases in Urumqi and Kashgar. The route distances and settlement categories come from real day-to-day operations, not from a map API.

## What's inside

| File | What it does |
| --- | --- |
| `itinerary.py` | Drive-time estimator for common Xinjiang routes, with rest-stop buffer |
| `settlement.py` | Group-tour settlement calculator (hotel / tickets / meals / vehicle / guide / insurance) |
| `templates/guest-reminder.md` | Copy-paste in-trip guest reminder template |
| `tests/test_toolkit.py` | Unit tests |

## Requirements

- Python 3.x
- No third-party packages — standard library only

## Installation

```bash
git clone https://github.com/corollaminalga-art/xinjiang-tour-ops-toolkit.git
cd xinjiang-tour-ops-toolkit
```

## Usage

### Drive-time estimate

```bash
python3 itinerary.py urumqi turpan
```

Output:

```python
{'km': 180, 'drive_h': 2.5, 'rest_stops': 1, 'total_h': 2.83}
```

Routes currently in the table (either direction works):

- Urumqi – Turpan, Urumqi – Tianchi (Heavenly Lake), Urumqi – Kanas, Kanas – Hemu
- Urumqi – Sayram Lake, Yining – Nalati
- Kashgar – Karakul Lake, Kashgar – Tashkurgan

The estimator adds a 20-minute rest stop every 2 hours of driving by default. In Python:

```python
from itinerary import estimate

estimate("urumqi", "kanas")
# {'km': 680, 'drive_h': 9.0, 'rest_stops': 4, 'total_h': 10.33}
```

### Group-tour settlement

All amounts are in CNY. Example: a 20-guest group with 60,000 CNY revenue.

```bash
python3 settlement.py --revenue 60000 --hotel 18000 --tickets 6000 \
  --meals 8000 --vehicle 12000 --guide 3000 --insurance 600
```

Output:

```python
{'cost': 47600.0, 'profit': 12400.0, 'margin': 0.2067}
```

In Python:

```python
from settlement import settle

settle(revenue=60000, hotel=18000, tickets=6000, meals=8000,
       vehicle=12000, guide=3000, insurance=600)
# {'cost': 47600, 'profit': 12400, 'margin': 0.2067}
```

### Guest reminder template

`templates/guest-reminder.md` is a fill-in template for the evening-before message to guests: date, route, drive distance and time, weather, what to bring, departure time and place, breakfast time, and notes. Copy it, replace the `{{...}}` placeholders, and paste it into your group chat.

## Tests

```bash
python3 -m unittest discover tests
```

## Contributing

Issues and pull requests are welcome — especially additional verified route distances (with the road conditions you observed) and settlement categories used by other ground handlers. Please keep contributions based on real operating experience; estimates should say so.

## License

[MIT](LICENSE)

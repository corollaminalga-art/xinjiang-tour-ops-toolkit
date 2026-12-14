# Xinjiang Tour Ops Toolkit

Free open-source toolkit for small tour operators and ground handlers in Xinjiang, China.

Maintained by Wei Zhang (老兵阿伟), 20 years of Xinjiang tour ground-handling experience, based in Urumqi and Kashgar.

## What's inside
- `itinerary.py` — drive-time estimator for common Xinjiang routes (distance table + rest-stop buffer)
- `settlement.py` — group-tour settlement calculator (hotel / tickets / meals / vehicle / guide / insurance)
- `templates/guest-reminder.md` — copy-paste in-trip guest reminder template
- `tests/` — unit tests, run with `python3 -m pytest` or `python3 -m unittest`

## Quick start
```bash
python3 itinerary.py urumqi turpan
python3 settlement.py --guests 20 --hotel 18000 --tickets 6000 --meals 8000 --vehicle 12000 --guide 3000 --insurance 600 --revenue 60000
```

## License
MIT

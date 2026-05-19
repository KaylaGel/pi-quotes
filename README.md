# whisplay-quotes

Displays a daily inspirational quote on a [Whisplay HAT](https://www.pisugar.com/products/whisplay-hat-for-pi-zero-2w-audio-display) (1.69" 240×280 LCD) for the Raspberry Pi Zero 2W.

## Setup

```bash
pip install -r requirements.txt
```

Enable SPI on the Pi: `raspi-config` → Interface Options → SPI → Yes.

## Run

```bash
python display_quote.py
```

## Auto-refresh (daily via cron)

```bash
crontab -e
```

Add:
```
@reboot  sleep 30 && cd /home/pi/whisplay-quotes && python display_quote.py
@daily   cd /home/pi/whisplay-quotes && python display_quote.py
```

## Adding quotes

Edit the `QUOTES` list in `display_quote.py`. Each entry is a tuple:

```python
("Your quote here.", "Author Name"),
```

The quote is seeded by today's date — it stays the same all day and changes at midnight.

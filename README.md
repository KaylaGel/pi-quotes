# whisplay-quotes

Displays a daily inspirational quote on a [Whisplay HAT](https://www.pisugar.com/products/whisplay-hat-for-pi-zero-2w-audio-display) (1.69" 240×280 LCD) for the Raspberry Pi Zero 2W.

## Setup

**1. Enable SPI** (required for the display)
```bash
sudo raspi-config
# Interface Options → SPI → Yes → Finish → reboot
```

**2. Install system dependencies**
```bash
sudo apt update
sudo apt install python3-pip python3-pil fonts-dejavu-core
```

**3. Get the code onto the Pi**

Clone from GitHub:
```bash
git clone https://github.com/kkgelman/whisplay-quotes.git
cd whisplay-quotes
```

Or copy from your Mac over the network:
```bash
scp -r /path/to/whisplay-quotes pi@<pi-ip-address>:~/
```

**4. Install Python dependencies**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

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

The `@reboot` line waits 30 seconds after boot before running, and `@daily` refreshes the quote at midnight.

## Adding quotes

Edit the `QUOTES` list in `display_quote.py`. Each entry is a tuple:

```python
("Your quote here.", "Author Name"),
```

The quote is seeded by today's date — it stays the same all day and changes at midnight.

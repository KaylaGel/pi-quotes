import random
import textwrap
import datetime
import time
from PIL import Image, ImageDraw, ImageFont
import st7789

DISPLAY = st7789.ST7789(
    port=0, cs=0, dc=27, backlight=22, rst=4,
    width=240, height=280,
    rotation=0, spi_speed_hz=80_000_000,
)

QUOTES = [
    ("The only way to do great work is to love what you do.", "Steve Jobs"),
    ("In the middle of every difficulty lies opportunity.", "Albert Einstein"),
    ("It does not matter how slowly you go as long as you do not stop.", "Confucius"),
    ("Life is what happens when you're busy making other plans.", "John Lennon"),
    ("The future belongs to those who believe in the beauty of their dreams.", "Eleanor Roosevelt"),
    ("Spread love everywhere you go.", "Mother Teresa"),
    ("When you reach the end of your rope, tie a knot in it and hang on.", "Franklin D. Roosevelt"),
    ("Always remember that you are absolutely unique.", "Margaret Mead"),
    ("Do not go where the path may lead, go instead where there is no path.", "Ralph Waldo Emerson"),
    ("You will face many defeats in life, but never let yourself be defeated.", "Maya Angelou"),
    ("The greatest glory in living lies not in never falling, but in rising every time we fall.", "Nelson Mandela"),
    ("In the end, it's not the years in your life that count. It's the life in your years.", "Abraham Lincoln"),
    ("Never let the fear of striking out keep you from playing the game.", "Babe Ruth"),
    ("Life is either a daring adventure or nothing at all.", "Helen Keller"),
    ("Many of life's failures are people who did not realize how close they were to success.", "Thomas A. Edison"),
]

BG     = (18, 18, 30)
QUOTE  = (230, 230, 230)
AUTHOR = (120, 180, 255)
MARK   = (60, 60, 90)


def render(quote, author):
    img  = Image.new("RGB", (240, 280), BG)
    draw = ImageDraw.Draw(img)

    try:
        font_quote  = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
        font_author = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
        font_mark   = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 48)
    except OSError:
        font_quote = font_author = font_mark = ImageFont.load_default()

    draw.text((10, 8), "“", font=font_mark, fill=MARK)

    lines = textwrap.wrap(quote, width=22)
    y = 55
    for line in lines:
        draw.text((16, y), line, font=font_quote, fill=QUOTE)
        y += 22

    draw.text((200, y - 10), "”", font=font_mark, fill=MARK)
    y += 30

    draw.line([(16, y), (224, y)], fill=(50, 50, 70), width=1)
    y += 12

    draw.text((16, y), f"— {author}", font=font_author, fill=AUTHOR)

    return img


def main():
    random.seed(datetime.date.today().toordinal())
    quote, author = random.choice(QUOTES)
    img = render(quote, author)
    DISPLAY.display(img)
    while True:
        time.sleep(3600)


if __name__ == "__main__":
    main()

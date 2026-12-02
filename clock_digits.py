"""Draw large clock digits on a MicroPython display."""

_STROKE_OFFSETS = ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1))
_DIGIT_GAP = 3


def _thick_strokes(draw_outline):
    """Draw an outline at five neighboring positions to thicken it."""
    def draw_digit(display, x, y):
        for dx, dy in _STROKE_OFFSETS:
            draw_outline(display, x + dx, y + dy)

    return draw_digit


@_thick_strokes
def draw_zero(display, x, y):
    top = y - 4
    bottom = y + 4

    display.ellipse(x, top, 10, 10, 1, False, 0b0011)
    display.ellipse(x, bottom, 10, 10, 1, False, 0b1100)
    display.line(x - 10, top, x - 10, bottom, 1)
    display.line(x + 10, top, x + 10, bottom, 1)


@_thick_strokes
def draw_one(display, x, y):
    display.line(x - 4, y - 9, x, y - 14, 1)  # Diagonal
    display.line(x, y - 14, x, y + 14, 1)      # Stem
    display.line(x - 4, y + 14, x + 4, y + 14, 1)  # Foot


@_thick_strokes
def draw_two(display, x, y):
    display.ellipse(x, y - 7, 8, 8, 1, False, 0b0011)
    display.line(x + 8, y - 7, x - 8, y + 15, 1)
    display.line(x - 8, y + 15, x + 8, y + 15, 1)


@_thick_strokes
def draw_three(display, x, y):
    display.ellipse(x, y - 7, 8, 8, 1, False, 0b1011)
    display.ellipse(x, y + 9, 8, 8, 1, False, 0b1101)


def draw_four(display, x, y):
    display.fill_rect(x - 9, y - 15, 3, 19, 1)
    display.fill_rect(x - 9, y + 1, 19, 3, 1)
    display.fill_rect(x + 5, y - 15, 3, 31, 1)


@_thick_strokes
def draw_five(display, x, y):
    display.line(x - 8, y - 14, x + 8, y - 14, 1)
    display.line(x - 8, y - 14, x - 8, y - 2, 1)
    display.line(x - 8, y - 2, x, y - 2, 1)
    display.ellipse(x, y + 6, 8, 8, 1, False, 0b1101)


@_thick_strokes
def draw_six(display, x, y):
    display.ellipse(x, y + 6, 8, 8, 1, False)
    display.line(x - 8, y + 3, x + 3, y - 12, 1)


@_thick_strokes
def draw_seven(display, x, y):
    display.line(x - 8, y - 14, x + 8, y - 14, 1)
    display.line(x + 8, y - 14, x - 5, y + 14, 1)


@_thick_strokes
def draw_eight(display, x, y):
    display.ellipse(x, y - 7, 7, 7, 1, False)
    display.ellipse(x, y + 9, 8, 8, 1, False)


@_thick_strokes
def draw_nine(display, x, y):
    display.ellipse(x, y - 6, 8, 8, 1, False)
    display.line(x + 8, y - 4, x - 5, y + 14, 1)


# The tuple index is the digit. Each entry gives its drawing function and
# its pixel width, including stroke thickness.
_DIGITS = (
    (draw_zero, 23),
    (draw_one, 11),
    (draw_two, 19),
    (draw_three, 19),
    (draw_four, 19),
    (draw_five, 19),
    (draw_six, 19),
    (draw_seven, 19),
    (draw_eight, 19),
    (draw_nine, 19),
)


def draw_hour(display, hour, x=None, y=None):
    """Draw an integer hour from 0 to 23, with (x, y) as the layout center."""
    if type(hour) is not int or not 0 <= hour <= 23:
        raise ValueError("hour must be an integer from 0 to 23")

    if x is None:
        x = display.width // 2
    if y is None:
        y = display.height // 2

    digits = [_DIGITS[int(character)] for character in str(hour)]
    total_width = sum(width for _, width in digits)
    total_width += _DIGIT_GAP * (len(digits) - 1)
    left = x - total_width // 2

    for draw_digit, width in digits:
        draw_digit(display, left + width // 2, y)
        left += width + _DIGIT_GAP


def draw_ten(display, x, y):
    draw_hour(display, 10, x, y)


def draw_eleven(display, x, y):
    draw_hour(display, 11, x, y)

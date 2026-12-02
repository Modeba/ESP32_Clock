import framebuf

SUN  = "01800180300c300c03c007e00ff0cff3cff30ff007e003c0300c300c01800180"
MOON = "08001800380078007800fc00fc00fe00ff00ff807ff27ffe3ffc1ff80ff00180"

def draw_sprite(display, sprite, x, y, width=16, height=16):
    data = bytearray.fromhex(sprite)
    bitmap = framebuf.FrameBuffer(data, width, height, framebuf.MONO_HLSB)
    display.blit(bitmap, x, y, 0)

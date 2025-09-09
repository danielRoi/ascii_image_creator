from PIL import Image
from bisect import bisect_left
from functools import wraps
import time

def timeit(func):
    @wraps(func)
    def timeit_wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        total_time = end_time - start_time
        print(f'Function {func.__name__}{args} {kwargs} Took {total_time:.4f} seconds')
        return result

    return timeit_wrapper


ascii_sort = " `.-':_,^=;><+!rc*/z?sLTv)J7(|Fi{C}fI31tlu[neoZ5Yxjya]2ESwqkP6h9d4VpOGbUAKXHm8RD#$Bg0MNWQ%&@"
brightness_levels = [0, 0.0751, 0.0829, 0.0848, 0.1227, 0.1403, 0.1559, 0.185, 0.2183, 0.2417, 0.2571, 0.2852, 0.2902,
                     0.2919, 0.3099, 0.3192, 0.3232, 0.3294, 0.3384, 0.3609, 0.3619, 0.3667, 0.3737, 0.3747, 0.3838,
                     0.3921, 0.396, 0.3984, 0.3993, 0.4075, 0.4091, 0.4101, 0.42, 0.423, 0.4247, 0.4274, 0.4293, 0.4328,
                     0.4382, 0.4385, 0.442, 0.4473, 0.4477, 0.4503, 0.4562, 0.458, 0.461, 0.4638, 0.4667, 0.4686,
                     0.4693,
                     0.4703, 0.4833, 0.4881, 0.4944, 0.4953, 0.4992, 0.5509, 0.5567, 0.5569, 0.5591, 0.5602, 0.5602,
                     0.565, 0.5776, 0.5777, 0.5818, 0.587, 0.5972, 0.5999, 0.6043, 0.6049, 0.6093, 0.6099, 0.6465,
                     0.6561, 0.6595, 0.6631, 0.6714, 0.6759, 0.6809, 0.6816, 0.6925, 0.7039, 0.7086, 0.7235, 0.7302,
                     0.7332, 0.7602, 0.7834, 0.8037, 0.9999]


def take_closest(myList, myNumber):
    """
    only works because the list is sorted. Returns closest value to myNumber.

    If two numbers are equally close, return the smallest number.
    """
    pos = bisect_left(myList, myNumber)
    if pos == 0:
        return myList[0]
    if pos == len(myList):
        return myList[-1]
    before = myList[pos - 1]
    after = myList[pos]
    if after - myNumber < myNumber - before:
        return after
    else:
        return before
    """list_len = len(list)
    while True:
        if myNumber > myList[list_len // 2]:"""



def average(args) -> float:
    return sum(args) / len(args)


@timeit
def get_ascii_art(path: str, *, offset: float = 0, resolution: int = None) -> str:
    text = ""
    im = Image.open(path)
    last_pixel = None

    if resolution:
        im = im.resize((resolution * im.width // im.height, resolution))

    for y in range(im.height):
        for x in range(im.width):
            brightness = average(im.getpixel((x, y))) / 255
            if last_pixel:
                brightness = average([brightness, last_pixel])
            last_pixel = brightness
            closest_ascii_brightness = take_closest(brightness_levels, brightness + offset)
            text += ascii_sort[brightness_levels.index(closest_ascii_brightness)]
        text += "\n"
    return text

if __name__ == '__main__':
    get_ascii_art("dog.jpg",resolution=500,offset=0)

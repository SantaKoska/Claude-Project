# IF I'M LATE, I'M THE PIZZA, Part 2 (SER=pizza EP=2 python3 tools/blender/shpost.py).
from pizza_post import WHO, KEY, clock
def config(S_, E_, DUR, C, WHITE):
    w = lambda i: S_(i) - .05
    return dict(SHOUT=(27,), SKIP=set(), ENDAT=DUR - 1.45, ENDCARD='END OF PART 2', TITLE="IF I'M LATE, I'M THE PIZZA", BLACK=[], ZOOM=[], WHO=WHO, KEY=KEY | {'dad': 'amber', 'one': 'amber'},
        CARDS=[],
        PIX=clock([(.35, w(2), 60, 56), (w(6), w(10), 21, 8), (w(10), w(11), 3, 2.01), (w(11), w(12), 2, 1.01), (w(12), w(13), 1, .01), (w(13), w(15), 0, 0)]),
        IMP=[(0, .0, .03), (w(2), .15, .04), (w(3), .0, .05), (w(4), .15, .04), (w(6), .15, .04), (w(10), .12, .04), (w(11), .12, .04), (w(12), .12, .04), (w(15), .18, .05), (E_(15) + .5, .0, .07), (w(20), .10, .03), (w(21), .10, .03), (w(22), .10, .03), (w(23), .12, .03), (w(27), .18, .05), (w(29) + .4, .12, .03), (w(38), .12, .05), (w(41) + .45, .12, .03), (w(43), .0, .03), (E_(43) + .15, .25, .07)])

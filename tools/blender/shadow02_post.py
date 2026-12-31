# The Boy Who Broke the Night, Part 2: what the finishing pass (EP=2 python3 tools/blender/shpost.py) needs to know: cards, word colours, impacts.
def config(S_, E_, DUR, C, WHITE):
    return dict(
        SHOUT=(0, 13, 25, 26, 39), SKIP=set(), ENDAT=DUR - 1.6, ENDCARD='END OF PART 2',
        KEY={"don't": 'red', 'foot': 'red', 'gone': 'red', 'lamp': 'amber', 'ten': 'amber', 'thousand': 'amber', 'hundred': 'amber', 'sun': 'amber', 'swallowed': 'red', 'born': 'warm', 'asleep': 'violet', 'grabs': 'orange', 'rule': 'amber', 'tiny': 'violet', 'please': 'violet', 'froze': 'teal', 'toe': 'amber', 'enough': 'red', 'every': 'amber', 'waved': 'amber', 'whatever': 'red', 'normal': 'warm', 'stopped': 'red'},
        CARDS=[('TEN MINUTES EARLIER', 1.29, 2.27, 600, 122, WHITE)],
        # (time, flash, zoom blur): the giant stands, every foot that lands, every bite, the lamps
        IMP=[(.56, .5, .05), (1.27, .7, .02), (4.62, .25, .02), (6.75, .3, .05), (16.0, .55, .07), (26.5, .35, .04), (40.17, .4, .03), (43.33, .35, .05), (44.32, .35, .06), (45.6, .35, .04), (47.36, .35, .04), (57.55, .9, .07), (58.29, .4, .03), (63.32, .25, .02), (64.79, .6, .05), (67.92, .15, .04)])

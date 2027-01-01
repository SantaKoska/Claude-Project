# what shvoice.py needs, read from build/<story><part>/phrases.json (written by storyvoice.py)
import os, json
_d = json.load(open(os.environ['PHRASES'])); _i = lambda d: {int(k): v for k, v in d.items()}
OUT, SRC, NAME, TEMPO, RMS, PITCH, EQ = (_d[k] for k in ('OUT', 'SRC', 'NAME', 'TEMPO', 'RMS', 'PITCH', 'EQ')); P = [tuple(p) for p in _d['P']]; SLOW, WET, GAIN, KEEP = _i(_d['SLOW']), _i(_d['WET']), _i(_d['GAIN']), _i(_d['KEEP']); FORM = tuple(_d['FORM'])

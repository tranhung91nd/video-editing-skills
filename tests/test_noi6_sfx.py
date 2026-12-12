"""Check the bundled effects without downloading video or starting Remotion."""
from pathlib import Path
import sys
import tempfile
import wave

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skills/1-video-noi-truoc-ong-kinh/noi-6-the-vang/scripts'))
from sfx import NAMES, SR, automatic, render_sfx, sample


def test_noi6_sfx():
    for name in NAMES:
        x = sample(name)
        assert x.shape[1] == 2 and 0 < np.abs(x).max() < 1, name

    plan = dict(shots=[[0, 1, 'a', 0, 'window', 'Hồ bơi'],
                       [1, 2, 'b', 0, 'window', 'Bầu trời đêm']],
                layers=[[0, 1, 'search', 'Sa Pa', '', .2], [1, 2, 'cap', 'Ly vang', '', .7]])
    names = [cue[1] for cue in automatic(plan)]
    assert names.count('whoosh') == 1
    assert {'typing', 'glass', 'water', 'night', 'sparkle'} <= set(names)

    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / 'test.wav'
        def mix(cfg):
            render_sfx(dict(plan, sfx=cfg), 60, path)
            with wave.open(str(path), 'rb') as w:
                assert (w.getframerate(), w.getnchannels(), w.getnframes()) == (SR, 2, 2*SR)
                return np.frombuffer(w.readframes(2*SR), '<i2').reshape(-1, 2)
        assert not mix(False).any()
        assert not mix({'volume': 0}).any()
        assert np.array_equal(mix({}), mix({'cues': [[0, 'typing']]}))
        cue = mix({'auto': False, 'cues': [[.5, 'water', .75, .5]]})
        assert not cue[:SR//2].any() and cue[SR//2:SR].any() and not cue[SR:].any()
        assert mix({'auto': False, 'cues': [[1.95, 'notify']]}).any()
        for invalid in ([-1, 'wind'], [2, 'glass'], [0, '../bad'], [0, 'click', 3]):
            try:
                mix({'auto': False, 'cues': [invalid]})
            except ValueError:
                continue
            raise AssertionError(invalid)


if __name__ == '__main__':
    test_noi6_sfx()
    print('Mẫu 6 SFX checks passed')

import json,unittest,threading,urllib.request,urllib.error
from pathlib import Path
from starstack.core import *
from starstack.server import create_server
class Stacking(unittest.TestCase):
    def test_mean_oracle(self):self.assertEqual(combine([[1,2],[3,6]],'mean')['image'],[2,4])
    def test_median_oracle(self):self.assertEqual(combine([[1],[9],[3]],'median')['image'],[3])
    def test_outlier_rejection(self):
        r=combine([[10],[10],[10],[10],[500]]);self.assertEqual(r['image'],[10]);self.assertEqual(r['rejected'],[1])
    def test_constant_stack(self):
        for m in METHODS:self.assertEqual(combine([[2,3]]*9,m)['image'],[2,3])
    def test_no_mutation(self):
        frames=[[1],[2],[100]];combine(frames);self.assertEqual(frames,[[1],[2],[100]])
    def test_invalid_stack(self):
        for frames in [[],[[]],[[1],[1,2]],[[float('nan')]],[[True]]]:
            with self.assertRaises(ValueError):combine(frames)
    def test_invalid_threshold(self):
        for t in [0,-1,True,float('inf')]:
            with self.assertRaises(ValueError):combine([[1]],threshold=t)
    def test_metrics_oracle(self):
        m=measure([12,14],[13,13]);self.assertEqual(m['rmse'],1);self.assertEqual(m['bias'],0);self.assertEqual(m['flux_error_percent'],0)
    def test_scene_determinism(self):self.assertEqual(scene(300),scene(300))
    def test_seed_rejection(self):
        for seed in [True,-1,1.5]:
            with self.assertRaises(ValueError):scene(seed)
    def test_pairing_and_split(self):
        b=json.loads(Path('results/benchmark.json').read_text());self.assertFalse(set(b['validation_seeds'])&set(b['test_seeds']));self.assertEqual(len(b['rows']),192);self.assertEqual(b['selected'],min(b['candidates'],key=lambda x:x['rmse']))
    def test_saved_replay(self):
        data=json.loads(Path('results/replays.json').read_text());b=json.loads(Path('results/benchmark.json').read_text())
        for s in data.values():
            for m in METHODS:
                actual=combine(s['frames'],m,b['selected']['threshold'])
                for a,v in zip(actual['image'],s['results'][m]['image']):self.assertAlmostEqual(a,v,places=8)
                self.assertEqual(actual['rejected'],s['results'][m]['rejected'])
class Server(unittest.TestCase):
    def test_routes(self):
        server=create_server(0);thread=threading.Thread(target=server.serve_forever);thread.start();base=f'http://127.0.0.1:{server.server_port}'
        try:
            with urllib.request.urlopen(base+'/benchmark.json') as r:self.assertTrue(json.load(r)['synthetic'])
            with self.assertRaises(urllib.error.HTTPError) as cm:urllib.request.urlopen(base+'/../starstack/core.py')
            self.assertEqual(cm.exception.code,404);cm.exception.close()
        finally:server.shutdown();server.server_close();thread.join()

import json, unittest
from app.engine import parse_delta, merge, empty_ledger, execute, export_skill

class ChainTests(unittest.TestCase):
    def setUp(self):
        self.config={'slots':[{'name':f'P{i}','kind':'demo','model':'fixture'} for i in range(8)],'passes':2,'max_elapsed_seconds':120,'timeout_seconds':5}
    def test_parse_json_fence(self):
        d=parse_delta('```json\n{"new_logic":["X"]}\n```')
        self.assertEqual(d['new_logic'],['X'])
    def test_invalid_schema_rejected(self):
        with self.assertRaises(ValueError):parse_delta('{"new_logic":"wrong"}')
    def test_merge_dedup(self):
        l=empty_ledger();d=parse_delta('{"new_logic":["Same","Same"]}')
        merge(l,d,1);merge(l,d,2)
        self.assertEqual(len(l['new_logic']),1)
        self.assertEqual(l['new_logic'][0]['stage'],1)
    def test_full_chain(self):
        run=execute('Create a dynamic container simulation',self.config)
        self.assertEqual(run['status'],'complete')
        self.assertEqual(len(run['stages']),16)
        self.assertEqual([s['number'] for s in run['stages']],list(range(1,17)))
        self.assertEqual([s['pass'] for s in run['stages']],[1]*8+[2]*8)
        self.assertTrue(run['ledger']['new_logic'])
        self.assertFalse(run['summary']['has_executed_code'])
        skill=export_skill(run)
        self.assertFalse(skill['execution']['available'])
    def test_failure_survives(self):
        def broken(s,sys,prompt,**kwargs):
            if 'STAGE_NUMBER: 5\n' in prompt: raise RuntimeError('injected failure')
            return json.dumps({'new_logic':['stable logic']})
        run=execute('Failure test',self.config,call=broken)
        self.assertEqual(run['status'],'partial_failure')
        self.assertEqual(run['summary']['stages_failed'],1)
        self.assertEqual(len(run['stages']),16)

if __name__=='__main__':unittest.main()

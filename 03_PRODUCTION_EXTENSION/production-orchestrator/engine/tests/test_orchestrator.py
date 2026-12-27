import json,tempfile,unittest
from pathlib import Path
from orchestrator import Orchestrator,ID_RE
class Tests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.project=Path(self.tmp.name); (self.project/'03_PRODUCTION_EXTENSION'/'production-orchestrator').mkdir(parents=True); self.app=Orchestrator(self.project); self.app.ensure()
 def tearDown(self): self.tmp.cleanup()
 def brief(self): return {'title':'Test task','module_code':'ORC','scene_code':'S01','description':'Test description','inputs':['in'],'expected_outputs':['out']}
 def test_create_and_register(self):
  t=self.app.create(self.brief()); self.assertRegex(t['task_id'],ID_RE); r=json.loads(self.app.registry.read_text()); self.assertEqual(len(r['registered_tasks']),1)
 def test_transition(self):
  t=self.app.create(self.brief()); self.assertEqual(self.app.transition(t['task_id'],'01_READY')['status'],'01_READY')
 def test_invalid_transition(self):
  t=self.app.create(self.brief())
  with self.assertRaises(ValueError): self.app.transition(t['task_id'],'06_DONE')
 def test_unknown_module(self):
  b=self.brief(); b['module_code']='BAD'
  with self.assertRaises(ValueError): self.app.create(b)
 def test_queue_refresh(self):
  self.app.create(self.brief()); q=json.loads(self.app.initial.read_text()); self.assertEqual(q['registered_task_count'],1)
if __name__=='__main__': unittest.main()

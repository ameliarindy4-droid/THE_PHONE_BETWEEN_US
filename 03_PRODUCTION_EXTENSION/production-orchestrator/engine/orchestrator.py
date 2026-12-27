#!/usr/bin/env python3
"""Local task orchestration engine for THE PHONE BETWEEN US."""
import argparse, json, re, subprocess, sys, hashlib
from datetime import datetime, timezone
from pathlib import Path

STATUSES={"00_BACKLOG","01_READY","02_IN_PROGRESS","03_BLOCKED","04_REVIEW","05_REVISION","06_DONE","07_CANCELLED"}
MODULES={"ORC":"production-orchestrator","LAS":"layer-animation-system","AUD":"audio-post-production","REN":"rendering-pipeline","QC":"production-quality-control"}
TRANSITIONS={"00_BACKLOG":{"01_READY","07_CANCELLED"},"01_READY":{"02_IN_PROGRESS","03_BLOCKED","07_CANCELLED"},"02_IN_PROGRESS":{"03_BLOCKED","04_REVIEW","07_CANCELLED"},"03_BLOCKED":{"01_READY","02_IN_PROGRESS","07_CANCELLED"},"04_REVIEW":{"05_REVISION","06_DONE","03_BLOCKED"},"05_REVISION":{"02_IN_PROGRESS","03_BLOCKED","07_CANCELLED"},"06_DONE":set(),"07_CANCELLED":set()}
ID_RE=re.compile(r'^TPBU-(ORC|LAS|AUD|REN|QC)-([A-Z0-9]{2,8})-(\d{4})$')
def now(): return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00','Z')
def dump(path,data):
    path.parent.mkdir(parents=True,exist_ok=True); tmp=path.with_suffix(path.suffix+'.tmp'); tmp.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8'); tmp.replace(path)
class Orchestrator:
    def __init__(self,project):
        self.project=Path(project).resolve(); self.base=self.project/'03_PRODUCTION_EXTENSION'/'production-orchestrator'; self.queue=self.base/'task-queue'; self.engine=self.base/'engine'; self.registry=self.queue/'TASK_ID_REGISTRY.json'; self.initial=self.queue/'INITIAL_TASK_QUEUE.json'; self.reports=self.engine/'reports'
    def read(self,p): return json.loads(p.read_text(encoding='utf-8-sig'))
    def ensure(self):
        for s in STATUSES: (self.queue/s).mkdir(parents=True,exist_ok=True)
        for p in [self.engine/'modules',self.engine/'tests',self.reports]: p.mkdir(parents=True,exist_ok=True)
        if not self.registry.exists(): dump(self.registry,{'project_id':'THE_PHONE_BETWEEN_US','id_format':'TPBU-[MODULE]-[SCENE]-[SEQUENCE]','module_codes':MODULES,'registered_tasks':[]})
        if not self.initial.exists(): dump(self.initial,{'project_id':'THE_PHONE_BETWEEN_US','queue_name':'INITIAL TASK QUEUE','schema_version':'0.1.0','queue_status':'INITIALIZED','registered_task_count':0,'tasks':[],'status_directories':sorted(STATUSES),'created_at':now()})
    def validate(self,b):
        req=['title','module_code','scene_code','description','inputs','expected_outputs']; missing=[k for k in req if k not in b or b[k] in (None,'',[])]
        if missing: raise ValueError('Missing fields: '+', '.join(missing))
        if b['module_code'] not in MODULES: raise ValueError('Unknown module_code')
        scene=str(b['scene_code']).upper()
        if not re.fullmatch(r'[A-Z0-9]{2,8}',scene): raise ValueError('scene_code must be 2-8 uppercase letters/numbers')
        if not isinstance(b['inputs'],list) or not isinstance(b['expected_outputs'],list): raise ValueError('inputs and expected_outputs must be arrays')
        return scene
    def tasks(self):
        out=[]
        for s in STATUSES:
            for p in (self.queue/s).glob('TPBU-*.json'):
                try: out.append(self.read(p))
                except Exception as e: out.append({'task_id':p.stem,'status':s,'read_error':str(e)})
        return out
    def refresh(self):
        ts=self.tasks(); q=self.read(self.initial) if self.initial.exists() else {}; q.update({'project_id':'THE_PHONE_BETWEEN_US','queue_name':'INITIAL TASK QUEUE','schema_version':'0.1.0','queue_status':'ACTIVE' if ts else 'INITIALIZED','registered_task_count':len(ts),'tasks':[{'task_id':t.get('task_id'),'status':t.get('status')} for t in ts],'status_directories':sorted(STATUSES),'updated_at':now()}); dump(self.initial,q); return ts
    def create(self,b):
        self.ensure(); scene=self.validate(b); r=self.read(self.registry); existing=[x['task_id'] for x in r.get('registered_tasks',[])]; code=b['module_code']; nums=[]
        for x in existing:
            m=ID_RE.match(x)
            if m and m.group(1)==code and m.group(2)==scene: nums.append(int(m.group(3)))
        tid=f'TPBU-{code}-{scene}-{max(nums,default=0)+1:04d}'
        if tid in existing: raise RuntimeError('Duplicate Task ID')
        t={'task_id':tid,'title':b['title'],'module_code':code,'module_name':MODULES[code],'scene_code':scene,'description':b['description'],'owner':b.get('owner','UNASSIGNED'),'created_by':b.get('created_by','PROJECT_DIRECTOR'),'priority':b.get('priority','MEDIUM'),'status':'00_BACKLOG','inputs':b['inputs'],'expected_outputs':b['expected_outputs'],'dependencies':b.get('dependencies',[]),'acceptance_criteria':b.get('acceptance_criteria',[]),'validation':{'schema_valid':True,'review_status':'PENDING'},'created_at':now(),'updated_at':now(),'execution_log':[],'error':None}
        dest=self.queue/'00_BACKLOG'/f'{tid}.json'
        if dest.exists(): raise FileExistsError(dest)
        dump(dest,t); r.setdefault('registered_tasks',[]).append({'task_id':tid,'module_code':code,'scene_code':scene,'status':'00_BACKLOG','file':f'00_BACKLOG/{tid}.json','created_at':t['created_at']}); dump(self.registry,r); self.refresh(); return t
    def locate(self,tid):
        if not ID_RE.match(tid): raise ValueError('Invalid Task ID format')
        found=list(self.queue.glob(f'*/{tid}.json'))
        if len(found)!=1: raise FileNotFoundError(f'Expected one task file; found {len(found)}')
        return found[0],self.read(found[0])
    def transition(self,tid,status,note=''):
        self.ensure()
        if status not in STATUSES: raise ValueError('Unknown status')
        old,t=self.locate(tid); before=t['status']
        if status not in TRANSITIONS[before]: raise ValueError(f'Forbidden transition {before} -> {status}')
        new=self.queue/status/old.name
        if new.exists(): raise FileExistsError(new)
        t['status']=status; t['updated_at']=now(); t.setdefault('execution_log',[]).append({'timestamp':now(),'event':'STATUS_TRANSITION','from':before,'to':status,'note':note}); dump(new,t); old.unlink()
        r=self.read(self.registry)
        for x in r.get('registered_tasks',[]):
            if x.get('task_id')==tid: x.update({'status':status,'file':f'{status}/{tid}.json'})
        dump(self.registry,r); self.refresh(); return t
    def status(self):
        ts=self.refresh(); counts={s:0 for s in sorted(STATUSES)}
        for t in ts:
            if t.get('status') in counts: counts[t['status']]+=1
        return counts
    def doctor(self):
        self.ensure(); checks=[]
        for s in sorted(STATUSES): checks.append((f'directory:{s}',(self.queue/s).is_dir()))
        for c,n in MODULES.items(): checks.append((f'module-folder:{c}',(self.base.parent/n).is_dir()))
        for name,p in [('registry-json',self.registry),('initial-queue-json',self.initial)]:
            try: self.read(p); ok=True
            except Exception: ok=False
            checks.append((name,ok))
        checks.append(('python-3.10+',sys.version_info>=(3,10)))
        result={'timestamp':now(),'passed':all(v for _,v in checks),'checks':[{'name':n,'passed':v} for n,v in checks]}; dump(self.reports/'DOCTOR_REPORT.json',result); return result
    def github(self):
        if not (self.project/'.git').exists(): return {'available':False,'message':'Project is not a Git repository'}
        try:
            run=lambda args: subprocess.check_output(['git','-C',str(self.project)]+args,text=True,stderr=subprocess.STDOUT).strip()
            return {'available':True,'branch':run(['branch','--show-current']),'remotes':run(['remote','-v']),'working_tree':run(['status','--short']),'push_performed':False}
        except Exception as e: return {'available':False,'message':str(e)}
    def github_stage(self):
        if not (self.project/'.git').exists(): raise RuntimeError('Git repository not found')
        rel='03_PRODUCTION_EXTENSION/production-orchestrator'; subprocess.check_call(['git','-C',str(self.project),'add','--',rel]); return {'staged_path':rel,'commit_performed':False,'push_performed':False}
    def report(self):
        d={'generated_at':now(),'project':'THE_PHONE_BETWEEN_US','task_counts':self.status(),'module_adapters':{k:{'name':v,'adapter_status':'INTERFACE_READY','external_execution':'NOT_AUTOMATED'} for k,v in MODULES.items()},'github':self.github()}; p=self.reports/'ORCHESTRATOR_STATUS_REPORT.json'; dump(p,d); return p

def main():
    p=argparse.ArgumentParser(); p.add_argument('--project',required=True); s=p.add_subparsers(dest='action',required=True)
    for a in ['doctor','test','status','github-check','github-stage']: s.add_parser(a)
    c=s.add_parser('create-task'); c.add_argument('--file',required=True)
    t=s.add_parser('transition'); t.add_argument('--task-id',required=True); t.add_argument('--status',required=True); t.add_argument('--note',default='')
    a=p.parse_args(); app=Orchestrator(a.project); app.ensure()
    if a.action=='doctor':
        x=app.doctor(); print(json.dumps(x,indent=2)); return 0 if x['passed'] else 2
    if a.action=='test':
        import unittest; result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.discover(str(app.engine/'tests'))); return 0 if result.wasSuccessful() else 1
    if a.action=='status': print(json.dumps(app.status(),indent=2)); print('Report:',app.report()); return 0
    if a.action=='github-check': print(json.dumps(app.github(),indent=2)); return 0
    if a.action=='github-stage': print(json.dumps(app.github_stage(),indent=2)); return 0
    if a.action=='create-task': print(json.dumps(app.create(json.loads(Path(a.file).read_text(encoding='utf-8-sig'))),indent=2,ensure_ascii=False)); return 0
    if a.action=='transition': print(json.dumps(app.transition(a.task_id,a.status,a.note),indent=2,ensure_ascii=False)); return 0
    return 1
if __name__=='__main__': raise SystemExit(main())

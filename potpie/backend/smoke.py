import os
os.environ['OPENROUTER_API_KEY']=''
from types import SimpleNamespace
from fastapi.testclient import TestClient
from app import main
c=TestClient(main.app)
assert c.get('/health').json()['mode']=='demo'
payload={'description':'I needed more practice before my interview','effort_level':0,'confidence_before':0}
r=c.post('/analyze',json=payload)
assert r.status_code==200 and len(r.json()['seven_day_recovery_plan'])==7
assert '0/10' in r.json()['false_beliefs_or_assumptions'][0]
assert c.post('/analyze',json={'description':'short'}).status_code==422
class Stub:
    async def run(self,prompt):
        return SimpleNamespace(output=main.FailureAnalysis.model_validate(r.json()))
main.OPENROUTER_API_KEY="offline-test"
assert main.build_agent()
main.agent=Stub()
assert c.post('/analyze',json=payload).json()==r.json()
print('Reflection agent passed demo, input validation and simulated structured result')

assert c.post('/analyze',json={'description':' '*25}).status_code==422
assert "mock" in main.generate_demo_response("The coding test in my interview went poorly",5,2,5).primary_root_cause

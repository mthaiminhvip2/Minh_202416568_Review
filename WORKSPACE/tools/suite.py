from pathlib import Path
import sys,os
root=Path(sys.argv[1]).resolve()
assert os.getenv("POSTGRES_DB") in ("dr202416568","fix202416568","drvn202416568","fixvn202416568") and os.getenv("POSTGRES_PORT")=="56568"
sys.path.insert(0,str(root/'tests/system'))
import run_system_tests as run
for var in ('CASES_FILE','RESULT_FILE','LOG_FILE'):
 setattr(run,var,root/'..'/'AUDIT'/(sys.argv[-1]+'-'+getattr(run,var).name))
run.write_spec()
raise SystemExit(run.run(None))

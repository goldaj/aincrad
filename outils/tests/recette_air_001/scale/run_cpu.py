import argparse,json,os,pathlib,resource,subprocess,time
p=argparse.ArgumentParser();p.add_argument('project',type=pathlib.Path);p.add_argument('output',type=pathlib.Path);p.add_argument('mode',choices=('glb','air','cache'));p.add_argument('--godot',default='godot');a=p.parse_args()
a.output.parent.mkdir(exist_ok=True,parents=True)
seq='e00003,e00003,e00004,e00004,e00016,e00016,e00003,e00004,e00016'
start=time.perf_counter();q=subprocess.run([a.godot,'--headless','--audio-driver','Dummy','--path',str(a.project),'--script','res://bench_cpu_air1.gd','--','--mode='+a.mode,'--keys='+seq],capture_output=True,timeout=90)
r=resource.getrusage(resource.RUSAGE_CHILDREN)
output=q.stdout.decode(errors='replace');err=q.stderr.decode(errors='replace')
if q.returncode or 'CPU_BENCH ' not in output or ('ERROR:' in output or 'ERROR:' in err):raise RuntimeError(output+err)
bench=json.loads(next(l[10:] for l in output.splitlines() if l.startswith('CPU_BENCH ')))
bench.update(elapsed_process_seconds=time.perf_counter()-start,peak_rss_mib=r.ru_maxrss/1024,cpu_user_seconds=r.ru_utime,cpu_system_seconds=r.ru_stime,stdout=output,stderr=err)
a.output.write_text(json.dumps(bench,indent=2)+'\n')
print(a.mode,round(bench['elapsed_process_seconds'],3),round(bench['peak_rss_mib'],2))

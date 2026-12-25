import ctypes,os,signal,subprocess,sys,time
exe,d=sys.argv[1:3]
k=ctypes.windll.kernel32; k.SetConsoleCtrlHandler(None,False)
signal.signal(signal.SIGINT,lambda *a:None)
p=subprocess.Popen([exe,sys.executable,'ci/tool.py',d])
t=time.time()
while not os.path.exists(d+'/ready') and time.time()-t<20: time.sleep(.05)
time.sleep(.5); s=time.time(); k.GenerateConsoleCtrlEvent(0,0)
while True:
    try: c=p.wait(20); break
    except KeyboardInterrupt: pass
r=lambda f:open(d+'/'+f).read() if os.path.exists(d+'/'+f) else None
open(d+'/result','w').write(f"exit {c} after {time.time()-s:.1f}s got={os.path.exists(d+'/got')} cleaned={os.path.exists(d+'/cleaned')} ctrl_c_count={r('cleaned')}")

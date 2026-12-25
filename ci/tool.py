import signal,sys,time
d=sys.argv[1]; hits=[]
signal.signal(signal.SIGINT,lambda *a:hits.append(1))
open(d+'/ready','w').close()
t=time.time()
while not hits and time.time()-t<20: time.sleep(.02)
open(d+'/got','w').close(); time.sleep(.5); open(d+'/cleaned','w').write(str(len(hits)))

import subprocess,sys,tempfile
for i in range(3):
    d=tempfile.mkdtemp()
    subprocess.run([sys.executable,'ci/driver.py',sys.argv[1],d],creationflags=subprocess.CREATE_NEW_CONSOLE,timeout=60)
    print(sys.argv[2],open(d+'/result').read(),flush=True)

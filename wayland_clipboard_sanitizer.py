def main():
 import subprocess
 t=subprocess.check_output(("wl-paste","-n"),text=True); subprocess.run(("wl-copy",),input=t.strip(),text=True)
if __name__=="__main__": main()

import paramiko, sys, os
pw=os.environ["LM_SSH_PASS"]
c=paramiko.SSHClient(); c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect("ssh.latincloud.app",port=22,username="lineamagnacomar",password=pw,timeout=20)
s=c.open_sftp()
op=sys.argv[1]
for a,b in zip(sys.argv[2::2],sys.argv[3::2]):
    (s.put if op=="put" else s.get)(a,b); print(op,a,b)
s.close(); c.close()

import subprocess, psutil
CREATE_SUSPENDED = 0x00000004
# reference: https://github.com/nektra/Deviare2/tree/master/Samples/Python/DenyAccessToTXT
# usage: helper functions to use deviare in Python
def GetPIDByProcessName(processName):
	for proc in psutil.process_iter():
		if proc.name == processName:
			return proc.pid

def startFunGetPID(target):
    pid = subprocess.Popen(target, CREATE_SUSPENDED).pid
    return pid
def hookFunForProcess(spyMgr, win_fun, funPID):
    try:
        print(f"hooking {win_fun} for pid: {funPID}")
        hook = spyMgr.CreateHook(win_fun, 0)
        hook.Attach(funPID, True)
        hook.Hook(True)
        return hook
    except Exception as e:
        print(f"hooking failed: {e}")
    # try:
    #     print(f'{win_fun} -> initial State: {hook.State()}')
    # except Exception as e:
    #       print(f'{win_fun} state check failed because {e}')
    return hook

def startFunandHook(spyMgr, win_fun, target):
    funPID = startFunGetPID(target)
    hook = hookFunForProcess(spyMgr, win_fun, funPID)
import ctypes

import win32com.client

MB_YESNO = 0x00000004
IDYES = 6

# reference: https://www.apriorit.com/dev-blog/727-win-guide-to-hooking-windows-apis-with-python
# usage: spymanager event class boilerplate
class SpyMgrEvents:
    # def OnProcessStarted(self, nktProcessAsPyIDispatch):
    #     nktProcess = win32com.client.Dispatch(nktProcessAsPyIDispatch)
    #     print(f'{nktProcess.Name} has started')
    # def OnProcessTerminated(self, nktProcessAsPyIDispatch):
    #     nktProcess = win32com.client.Dispatch(nktProcessAsPyIDispatch)
    #     print(f'{nktProcess.Name} has terminated')
    def OnFunctionCalled(self, nktHookAsPyIDispatch, nktProcessAsPyIDispatch, nktHookCallInfoAsPyIDispatch):
        nktProcess = win32com.client.Dispatch(nktProcessAsPyIDispatch)
        nktHookCallInfo = win32com.client.Dispatch(nktHookCallInfoAsPyIDispatch)
        nktHook = win32com.client.Dispatch(nktHookAsPyIDispatch)
        MessageBox = ctypes.windll.user32.MessageBoxW
        choice = MessageBox(None, f"{nktProcess.Name} is attempting to use {nktHook.FunctionName}. Terminate process? Enter Y/n", "Suspicious Behaviour", MB_YESNO)
        if (choice == IDYES):
            print("Terminating process")
            try:
                nktProcess.Terminate(1)
                print(f"{nktProcess.Name} successfully terminated")
            except Exception as e:
                print(f"Could not terminate {nktProcess}")
                exit()
            # self.TerminateProcess(nktProcess, 1)
            return
        else:
            return
        # if (nktHookCallInfo.IsPreCall):
        #     choice = MessageBox(None, f"{nktProcess.Name} is attempting to use {nktHook.FunctionName}. Terminate process? Enter Y/n", "Suspicious Behaviour", MB_YESNO)
        #     if (choice == IDYES):
        #         print("Terminating process")
        #         nktProcess.Terminate(1)
        #         # self.TerminateProcess(nktProcess, 1)
        #     else:
        #         return
                

    # def OnThreadStarted(self)
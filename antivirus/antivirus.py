#!/usr/bin/env python3

import time

import yara_x, pathlib, win32com.client, ctypes, psutil, pythoncom
import SpyEvents
from helperAV import *

rules = yara_x.compile('''
  import "hash"
  rule overWritesFiles { 
    meta: 
      behaviour = "list directory contents, overwrite files, access url"
    strings: 
      $open_file_write_mode = /with open(.+, *'w' *,.+) as/ nocase
      $list_dir_contents = /os.listdir(.+)/
      $open_web = /webbrowser.open/
    condition: 
      ($open_file_write_mode and $list_dir_contents and $open_web) or hash.sha256(0, filesize) == "2808b9504d0d224b0c8fe85cc0bf6eae20139a7fed80222688aa857ed64fb1ef"
  }
''')
# reference: https://isc.sans.edu/diary/26530, https://medium.com/@iramjack8/an-overview-of-windows-api-calls-a3cb07ca2527
# usage: get list of suspicious windows API calls potentially used in malware 
suspicious_win_calls = [
   'ole32.dll!CoCreateInstance',
   'kernel32.dll!GetProcAddress',
   'kernel32.dll!CreateThread',
   'kernel32.dll!CreateProcessA',
   'kernel32.dll!IsDebuggerPresent',
   'kernel32.dll!FindFirstFileW',
   'kernel32.dll!FindNextFileW',
   'kernel32.dll!CreateFileW',
   'kernel32.dll!WriteFile',
   'user32.dll!SetWindowsHookExA', 
   'user32.dll!GetAsyncKeyState',
   'user32.dll!GetKeyNameTextA', 
   'winhttp.dll!WinHttpOpen',
   'winhttp.dll!WinHttpConnect',
   'wininet.dll!HttpSendRequestA',
   'winhttp.dll!WinHttpOpenRequest',
   'ws2_32.dll!send',
   'libportaudio64bit.dll!Pa_Initialize',
   'libportaudio64bit.dll!Pa_ReadStream',
   'libportaudio32bit.dll!Pa_ReadStream',
   'libportaudio64bit.dll!Pa_OpenStream',
   'libportaudio32bit.dll!Pa_OpenStream',
   'urlmon.dll!URLDownloadToFileA',
   'user32.dll!GetClipboardData'
]

def scan_file(targetPath):
  scanner = yara_x.Scanner(rules)
  results = scanner.scan_file(targetPath)

  for rule in results.matching_rules:
      print(f"Match found! Matched with {rule.identifier}, with feature {rule.metadata}")


# param: target_fun - path to executable program 
def check_behaviour(target_fun):
  spyMgr = win32com.client.DispatchWithEvents('DeviareCOM.NktSpyMgr', SpyEvents.SpyMgrEvents)
  spyMgr.Initialize()
  MessageBox = ctypes.windll.user32.MessageBoxW
  target_pid = startFunGetPID(target_fun)
  # process, continue_event = spyMgr.CreateProcess(target_fun, True, None)

  print("Initialising suspect program")
  time.sleep(5)
  for call in suspicious_win_calls:
    time.sleep(0.05)
    pythoncom.PumpWaitingMessages()
    print(f"Checking {call} usage")
    try:
      # hookFunForProcess(spyMgr, call, process)
      hookFunForProcess(spyMgr, call, target_pid)
    except Exception as e:
      print(f"failed hook due to {e}")
      exit()
  MessageBox(None, 'Press OK to close mcCoffee.', 'mcCoffee', 0)


if __name__ == "__main__":
  print("Welcome to mcCoffee antivirus")
  sus_file = input("enter the path of the file to scan")
  choice = input("Type 's' to scan for known viruses, type 'b' to check a file's behaviour: ")
  if choice.lower() == 's':
    scan_file(sus_file)
  elif choice.lower() == 'b':
    check_behaviour(sus_file)
  else:
    print("invalid input: enter s or b")
    exit()

  # start = time.time()
  # while time.time() - start < 20:
  #   pythoncom.PumpWaitingMessages()
  #   time.sleep(0.05)
  # try:
  #   resume(process)
  # except Exception as e:
  #   print(f"Failed to resume Error: {e}")
  #   exit()
  # try:
  #   while True:
  #     pythoncom.PumpWaitingMessages() 
  #     time.sleep(1)
  # except KeyboardInterrupt:
  #   print("exiting mcCoffee")
  #   exit()
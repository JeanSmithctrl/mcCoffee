#include <windows.h>
#include <detours.h>
#include <stdio.h>
#include <iostream>
#include <mmeapi.h>

// target pointer to target function 
// MMRESULT waveInOpen(
//   LPHWAVEIN       phwi,
//   UINT            uDeviceID,
//   LPCWAVEFORMATEX pwfx,
//   DWORD_PTR       dwCallback,
//   DWORD_PTR       dwInstance,
//   DWORD           fdwOpen
// );
struct wav_param {
  LPHWAVEIN       phwi;
  UINT            uDeviceID;
  LPCWAVEFORMATEX pwfx;
  DWORD_PTR       dwCallback;
  DWORD_PTR       dwInstance;
  DWORD           fdwOpen;   
};

static MMRESULT (WINAPI * waveInOpen_origin)(
  LPHWAVEIN       phwi,
  UINT            uDeviceID,
  LPCWAVEFORMATEX pwfx,
  DWORD_PTR       dwCallback,
  DWORD_PTR       dwInstance,
  DWORD           fdwOpen
) = waveInOpen;

// detour function with same function signature
MMRESULT WINAPI hook_fn(
  LPHWAVEIN       phwi,
  UINT            uDeviceID,
  LPCWAVEFORMATEX pwfx,
  DWORD_PTR       dwCallback,
  DWORD_PTR       dwInstance,
  DWORD           fdwOpen
) {
    char res;
    std::cout << "Program is attempting microphone access. Allow? [Y/n]";
    std::cin >> res;
    if (res == 'Y' || res == 'y') {
        return waveInOpen_origin(phwi, uDeviceID, pwfx, dwCallback, dwInstance, fdwOpen);
    } else  {
        // Terminate process
        // this is at the user level. Real AV would have kernel permissions.  
        std::cout << "Terminating current process.";
        return MMSYSERR_NODRIVER;
        TerminateProcess(GetCurrentProcess(), 0);
    }
}

// reference: https://github.com/microsoft/detours/wiki/Using-Detours
// usage: example for using detour to hook into functions 
BOOL WINAPI DllMain(HINSTANCE hinst, DWORD dwReason, LPVOID reserved) {
    if (DetourIsHelperProcess()) return TRUE;

    if (dwReason == DLL_PROCESS_ATTACH) {
        DetourRestoreAfterWith();

        DetourTransactionBegin();
        DetourUpdateThread(GetCurrentThread());
        DetourAttach((PVOID*)&waveInOpen_origin, (PVOID)hook_fn);
        DetourTransactionCommit();
    } else if (dwReason == DLL_PROCESS_DETACH) {
        DetourTransactionBegin();
        DetourUpdateThread(GetCurrentThread());
        DetourDetach((PVOID*)&waveInOpen_origin, (PVOID)hook_fn);
        DetourTransactionCommit();
    }
    return TRUE; 
}
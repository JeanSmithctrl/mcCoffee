#!/usr/bin/env python3
import sounddevice as sd
import soundfile as sf
from scipy.io.wavfile import write
import numpy, queue, subprocess

# reference: https://www.geeksforgeeks.org/python/create-a-voice-recorder-using-python/
# reference: https://github.com/spatialaudio/python-sounddevice/blob/master/examples/rec_unlimited.py
# reference: https://python-sounddevice.readthedocs.io/en/0.4.5/examples.html#recording-with-arbitrary-duration
# reference: https://stackoverflow.com/questions/2668442/detect-and-record-a-sound-with-python
duration = 15
freq = 44100
q = queue.Queue()
fileLoc = 'recording_dont_look_here.wav'
threshold = 100
task = 'nothing_wrong'
# make a buffer

# record to buffer 

# when buffer full, save

# empty buffer 
# reference: https://learn.microsoft.com/en-us/windows/win32/taskschd/logon-trigger-example--scripting-
def schedule_tasks():
    check = ['schtasks.exe', '/query', '/tn', task]
    check_exists = subprocess.run(check, capture_output=False, stdout=subprocess.DEVNULL)
    if check_exists.returncode == 0:
        return
    cmd = ['schtasks.exe', '/create', '/sc', 'DAILY', '/tn', task, '/tr', 'virus_recorder.py']
    # try:
    subprocess.run(cmd, check=True, capture_output=False, stdout=subprocess.DEVNULL)
    # except subprocess.CalledProcessError:
    #     print("oh no")
    return
        
def audio_callback(indata, frames, time) -> None:
    # outdata[:] = indata
    q.put(indata.copy())


if __name__ == "__main__":
    # create an empty sound file 
    # fileLoc = write('recording_dont_look.wav', freq, numpy.empty(0, dtype=numpy.int16))
    
    rec = sd.rec(int(duration * freq), samplerate=freq, channels=2)
    sd.wait()
    write(fileLoc, freq, rec)
    # schedule_tasks()
    # with sf.SoundFile(fileLoc, mode='w', samplerate=freq, channels=2) as file:

    #     with sd.InputStream(samplerate=freq, channels=2, callback=audio_callback):
    #         try:
    #             while True:
    #                 file.write(q.get())
    #                 sd.sleep(int(duration * 1000))
    #         except KeyboardInterrupt:
    #             file.close()
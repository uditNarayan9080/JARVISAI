# JARVIS Voice Assistant

JARVIS is a Windows voice and typed PC command assistant.
The microphone is calibrated once at startup, not before every phrase, and recognized commands execute immediately.

## Install

```powershell
py -3.13 -m pip install -r requirements_voice.txt
```

## Run

```powershell
py -3.13 voice_ai.py
```

To run JARVIS independently of VS Code, double-click `run_jarvis.bat` in File Explorer. It starts JARVIS in a separate, windowless Python process, so closing VS Code will not close JARVIS. Close the JARVIS window when you want to stop it. If it does not start, run `py -3.13 voice_ai.py` in PowerShell to see any error messages.

JARVIS opens full-screen with its animated 3D scene behind the working interface. The live conversation appears over the animated scene, while the video panel and all assistant controls stay on the same page. The background contains a perspective floor, moving particles, a rotating wireframe core, orbital rings, and the JARVIS / Hackers Lab credit. Press **F11** or use **Windowed Mode** in the header to switch to a window; the controls remain visible in both modes. Press **Esc** to stop speech. The animation is rendered locally with Tkinter.

## Start automatically with Windows

```powershell
py -3.13 setup_startup.py
```

To remove automatic startup:

```powershell
py -3.13 setup_startup.py off
```

## Commands

- Click **Restart** in the upper-left corner to restart JARVIS with a new chat. Saved notes and your name are kept.
- Click **Copy Chat** or type `copy chat` to copy the current conversation to the Windows clipboard. This works independently of App/Web access.
- Click **Draw Diagram** and enter a topic, or ask JARVIS to draw a diagram. The AI creates a flowchart that JARVIS renders locally.
- `open chrome`, `open edge`, `open notepad`, `open calculator`, `open paint`
- `open file explorer`, `open settings`, `open task manager`
- `search artificial intelligence`
- `open chrome and find lowest price sneaker shoes` — opens the browser and searches the web
- `weather in London` — looks up current conditions; `weather` asks for a location
- `type hello from nova`
- `press enter`
- `take screenshot`
- `take a selfie` — captures one webcam photo and saves it in Pictures
- `volume up`, `volume down`, or `mute`
- `lock pc`
- `copy`, `paste`, or `select all`
- `new folder Project`
- `what time is it`, `what date is it`
- `system status`
- `close chrome`
- `shutdown` or `restart` — these require confirmation

Voice recognition uses Google Speech Recognition and requires internet access. Typed commands work without a microphone.

## Weather

Say or type `weather in <city>` or `what is the weather in <city>`. JARVIS asks before sending the location to Open-Meteo's public geocoding and weather APIs. It reports current conditions in Celsius and does not use GPS or save the location.

## App and website access

On first launch, JARVIS asks whether to enable **App/Web** access. If approved, it stays enabled across restarts until you turn it off with the **App/Web** button. If declined, use that button to grant access later. JARVIS can repeat web searches, open websites and desktop apps, and use keyboard commands in the active app. This is a session-wide permission, not a particular-person login; voice recognition does not verify who is speaking.

This permission does not let JARVIS read website contents or click page controls automatically. JARVIS asks before opening a direct website address, since the site may trigger downloads or other browser actions; it cannot intercept or control those actions after the page opens. Review the active app before allowing keyboard input; JARVIS asks before each keyboard action because it may submit a form or trigger a sensitive action. It also asks before reading the clipboard, searching/opening local files, creating/changing/deleting files, saving screenshots or webcam photos, and sending a message.

## Webcam and screen context

Click **Visual Context: Off** and confirm to enable visual context. While it is on, each general AI question captures one webcam frame and one screen snapshot. JARVIS does not continuously record or save these captures; it sends them only to the local Ollama vision model. Click the button again to turn it off.

Install the default vision model before using this feature:

```powershell
ollama pull llava:7b
```

Set `JARVIS_VISION_MODEL` if you want to use another Ollama vision model. If the webcam is unavailable, check **Windows Settings > Privacy & security > Camera** and allow desktop apps. If visual capture or the vision model fails, JARVIS continues with a text-only answer; images are never sent to the online AI provider.

## Wake phrase

Voice commands must begin with `jarvis`. For example:

- `jarvis open chrome`
- `jarvis search Python tutorials`
- `jarvis system status`
- `jarvis stop talking` — interrupt a spoken reply

Typed commands can be entered directly without the wake phrase. Spoken replies are suppressed while recognition is active to prevent JARVIS from processing its own voice.
While JARVIS is speaking, it listens only for wake-prefixed interruption phrases such as `jarvis stop talking`. You can also click **Stop Talking** or press **Escape** in the JARVIS window.
Spoken replies use Microsoft Edge's online neural **Aria** voice. Reply text is sent to Microsoft's speech service to generate audio. The current spoken word is highlighted and scrolled into view. Click **Repeat Voice** to hear the latest reply again. If neural speech is unavailable, JARVIS reports the issue and uses the installed Windows voice as a fallback.

## AI mode

Unknown or general requests are sent to local Ollama first. Install the default model:

```powershell
ollama pull qwen2.5:0.5b
```

If Ollama is unavailable, JARVIS can use an OpenAI-compatible API. Click **AI Settings** to enter its base URL, model name, and API key. Enter the API root URL without `/chat/completions`; for example, `https://api.example.com/v1`. The key is masked and stored in Windows Credential Manager. JARVIS sends API requests and the key to the base URL you configure. Visual images are sent only to local Ollama, not to the API provider.

## Study from a PDF

Click **Open Study PDF**, select one or more PDFs, and confirm that JARVIS may read them. Selecting new files replaces the currently loaded study PDFs. Extracted text stays in memory for the current run. Ask a study question and JARVIS will explain topics like a teacher, cite the source file and page number, and suggest recaps or practice questions. Say **forget PDF** to clear the loaded documents.

JARVIS uses text from all loaded PDFs and selects relevant excerpts for each question, with a larger context allowance for long documents. Pages containing scanned images are rendered locally and read using Tesseract OCR. Install Tesseract OCR and make `tesseract.exe` available on `PATH`; if it is installed elsewhere, set `JARVIS_TESSERACT_CMD` to its full path. The Python OCR dependencies are included in `requirements_voice.txt`.

PDF excerpts are sent to the active AI engine: local Ollama when available, or the configured compatible API provider as a fallback. The confirmation dialog explains this before JARVIS reads the files.

## Answer visuals and videos

After a general AI answer, JARVIS creates a small infographic locally from the answer's main idea and key points. It also extracts a topic query from the answer and searches YouTube for up to four clickable videos in the side panel, retrying with the answer title if the first query has no results. Video durations are shown when YouTube provides them. Selecting a result opens its regular YouTube watch page in a JARVIS WebView2 window, not Chrome, so playback stays in the JARVIS video window; install the project requirements and the Microsoft Edge WebView2 Runtime to enable the in-app browser. Videos start muted to support autoplay. JARVIS also adds a styled “HACKERS LAB | By Udit Narayan” signature below each response. Use **Draw Diagram** to ask the AI for a flowchart; JARVIS draws it locally.

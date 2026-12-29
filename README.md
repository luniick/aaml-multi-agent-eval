# AAML: AutoGen vs. a BabyAGI-style Task Loop for Audio Transcription and Translation

Master's course project at LMU Munich by Sebastian Loftus and Karen Luna Samanez.

We compared two ways of orchestrating the same LLM pipeline — transcribe English speech with Whisper, then translate the transcript to Spanish with GPT-3.5-turbo — and measured how long each step takes and how much the translations vary between runs:

| Notebook | Orchestration |
| --- | --- |
| `whisper_audio_parallel.ipynb` | **AutoGen** (pyautogen 0.2): an assistant agent calls two registered tools, transcription and translation. Translation runs line by line in a `multiprocessing` pool (`worker.py`). |
| `whisper_babyagi_audio.ipynb` | A **BabyAGI-style** task loop that we implemented ourselves: transcription and translation tasks are queued per audio file and executed with a thread pool. |

Test data: English audio chunks from the [GigaSpeech](https://github.com/SpeechColab/GigaSpeech) XS subset (about 0.2 hours). The dataset is not included; it requires accepting its terms of use.

## Setup

```bash
pip install -r requirements.txt
# ffmpeg is needed by pydub and is installed with the system package manager, e.g.
sudo apt install ffmpeg
export OPENAI_API_KEY=...   # never commit the key
```

Put the `.wav` chunks into `xs_chunks_0000/` (or change the path in the notebook) and run the notebooks top to bottom. The AutoGen notebook prints the time of both tools at the end; the BabyAGI-style notebook prints them and writes the transcriptions and translations to `transcription_1.csv`.

## Notes

- The two set-ups differ on purpose: AutoGen lets the LLM decide which tool to call on one concatenated audio file, while the task loop fixes the order and processes the files in parallel. Timings therefore compare orchestration approaches, not identical workloads.
- The Whisper model is `small`, quantised to int8, on CPU (`faster-whisper`).

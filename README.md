# AAML: Evaluating AutoGen and BabyAGI Frameworks

## Overview

In this research, we evaluate the performance of the AutoGen and BabyAGI agent frameworks for managing the transcription and translation of audio files, using OpenAI's Whisper and GPT-3.5-turbo models. The gigaspeech dataset serves as our testing ground to compare these frameworks across various computational setups, from single CPU nodes to multiple nodes. Our focus extends beyond task execution times to include the qualitative aspects of translation variability, providing insights into scalability and efficiency. This repository includes the necessary scripts and notebooks for reproducing our experiments and further exploration.

## Installation

To set up your environment for running the experiments, follow these steps. Make sure you have Python installed on your system.

1. Clone the repository:
2. Install required packages:

pip install notebook==7.1.3

pip install pandas==2.2.2

pip install openai==1.20.0

pip install faster-whisper==1.0.1

pip install ipywidgets==8.1.2

pip install pydub==0.25.1

pip install pyautogen==0.2.26

pip install ffmpeg==4.4.2

## Usage

To start working with the notebooks and scripts included in this project, perform the following steps:

1. Open the notebook named `whisper_audio_parallel.ipynb` to evaluate AutoGEN.
2. Open the notebook named `whisper_babyagi_audio.ipynb` to evaluate BabyAGI
3. Follow the instructions within the notebook to run the experiment.
4. Change the paths to your input audio files and desired output files.

## Authors

- Sebastian Loftus
- Karen Luna Samanez


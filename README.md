# Assignment 1 - RLHF Implementation

## Overview
This project implements a stronger RLHF assignment pipeline using:

- a base open-source LLM,
- supervised fine-tuning (SFT),
- reward modeling on preference datasets,
- PPO-based RLHF alignment,
- and final comparison across multiple settings.

The current main notebook is [assignment.ipynb](/Users/alien/Downloads/assignment%201%20-%20Advanced%20AI/assignment1-rlhf/assignment.ipynb).

## Locked Experiment Design

### Base Model
- `HuggingFaceTB/SmolLM2-135M`

### SFT Dataset
- `HuggingFaceH4/ultrachat_200k`

### Preference Datasets
- `HuggingFaceH4/ultrafeedback_binarized`
- `Dahoas/full-hh-rlhf`

### Main RLHF Algorithm
- `PPO`

### Optional Extension
- `DPO`

### Finetuning Strategy
- `LoRA`

## Planned Final Comparison
- `Base`
- `SFT`
- `PPO-UF`
- `PPO-HH`

## Repository Structure
- `assignment.ipynb`: primary notebook for the assignment submission
- `requirements.txt`: Python dependencies
- `.gitignore`: local and generated-file exclusions
- `README.md`: setup and project notes
- `rlhf-env/`: local Python environment currently used for development

## Notebook Roadmap
The notebook is structured into these sections:

1. Locked experiment design
2. Environment setup and reproducibility scaffold
3. Base model loading
4. Baseline evaluation
5. SFT data preparation
6. SFT training
7. SFT evaluation
8. Preference dataset preparation
9. Reward model 1 training
10. Reward model 2 training
11. Reward model evaluation
12. PPO training with UltraFeedback reward model
13. PPO training with HH-RLHF reward model
14. Final evaluation
15. Limitations and reflection
16. Export of results for report writing

## Reproducibility Notes
- Fixed random seed is used throughout the notebook.
- All important paths are defined in one configuration section.
- The notebook creates `outputs/` and `figures/` automatically when run.
- The same prompt set should be reused across all model comparisons.

## Running The Project
1. Create and activate a Python environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Open Jupyter and run:

```bash
jupyter notebook assignment.ipynb
```

## Important Note
The project root has been cleaned to keep only the active deliverable files and the local environment. The main deliverable should now be built in `assignment.ipynb`.

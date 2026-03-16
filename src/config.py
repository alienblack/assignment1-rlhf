BASE_MODELS = {
    "smollm": "HuggingFaceTB/SmolLM2-135M",
    "qwen": "Qwen/Qwen2.5-0.5B"
}

PREFERENCE_VARIANTS = {
    "helpful": "to_be_decided",
    "safe": "to_be_decided"
}

PATHS = {
    "raw_data": "data/raw/",
    "processed_data": "data/processed/",
    "sft_models": "models/sft/",
    "reward_models": "models/reward/",
    "dpo_models": "models/dpo/",
    "results": "results/"
}
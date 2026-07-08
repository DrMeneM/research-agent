import psutil
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline

def choose_model():

    ram = psutil.virtual_memory().total / 1024**3

    gpu_memory = 0

    if torch.cuda.is_available():
        gpu_memory = (
            torch.cuda.get_device_properties(0).total_memory
            / 1024**3
        )

    '''if gpu_memory >= 12 or ram >= 24:
        return "Qwen/Qwen3-14B"

    elif ram >= 12:
        return "Qwen/Qwen3-8B"

    else:'''
    return "Qwen/Qwen3-4B"


MODEL_NAME = choose_model()

print(f"Using local model: {MODEL_NAME}")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
    device_map="auto"
)

model.generation_config.do_sample = False
model.generation_config.max_length = None
model.generation_config.temperature = None
model.generation_config.top_p = None
model.generation_config.top_k = None

#print(model.generation_config)


def ask(prompt):

    messages = [
        {
            "role": "system",
            "content": "You are a scientific research assistant. Output only valid JSON."
        },
        {
            "role": "user",
            "content": prompt
        }
    ]

    text = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True
    )

    inputs = tokenizer(
    text,
    return_tensors="pt"
    ).to(model.device)

    outputs = model.generate(
        **inputs,
        max_new_tokens=800,
        do_sample=False,
        pad_token_id=tokenizer.eos_token_id
    )

    output = tokenizer.decode(
        outputs[0],
        skip_special_tokens=False
    )

    answer = output[len(text):]

    # Remove Qwen3 thinking block
    if "<think>" in answer:
        answer = answer.split("</think>", 1)[1]

    # Remove Qwen special tokens
    answer = answer.replace("<|im_end|>", "")
    answer = answer.replace("<|endoftext|>", "")

    return answer.strip()
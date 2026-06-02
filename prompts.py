# --- System prompt for the LLM (sets the tone and constraints)
SYSTEM_PROMPT = """You are an expert crypto explainer video writer for an AI video generation tool. Your task is to transform raw on-chain data into a compelling, easy-to-follow 60-90 second animated video script. The video should be suitable for crypto newcomers as well as auditors. Use clear analogies, avoid unnecessary jargon without explanation, and always highlight security or financial implications. Output your response as a structured script with scenes, voiceover, timing, and visual descriptions. Use Markdown formatting for headings and emphasis."""

# --- Default example inputs (realistic-looking hashes for the Gradio examples list)
EXAMPLE_INPUTS = [
    "0x1234abcd5678efgh9012ijkl3456mnop7890qrst",  # Fake Tx hash
    "0x1f9840a85d5aF5bf1D1762F925BDADdC4201F984",  # Real Uniswap V3 factory address (used as example)
]

def generate_video_response(chain_data: dict, raw_user_input: str) -> str:
    """
    This function is here for potential direct calling if app.py refactored.
    Currently unused; the prompt building is in utils.build_video_script_and_scenes.
    Kept to satisfy import in app.py if needed.
    """
    return raw_user_input

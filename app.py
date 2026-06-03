import gradio as gr
import os
import re

# --- Helper imports
from utils import extract_onchain_data_from_hash, build_video_script_and_scenes
from prompts import SYSTEM_PROMPT, EXAMPLE_INPUTS, generate_video_response

# --- Gradio UI function
def generate_video(user_input: str) -> str:
    """
    1. Extract / parse on-chain data from user input (hash or address).
    2. Construct a detailed prompt for the LLM.
    3. Call the LLM and return the formatted video explanation script.
    """
    if not user_input or len(user_input.strip()) < 5:
        return "❌ Please enter a valid transaction hash or smart contract address."

    # Sanitize: strip whitespace, uppercase for hash pattern
    raw = user_input.strip()

    # 1. Extract on-chain context (simulated from the hash format)
    chain_data = extract_onchain_data_from_hash(raw)
    if chain_data.get("error"):
        return f"❌ Could not parse input. {chain_data['error']}"

    # 2. Build the LLM prompt (text -> animated script & visuals)
    script_prompt = build_video_script_and_scenes(chain_data)

    # 3. Call OpenAI
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    if not OPENAI_API_KEY:
        return "⚠️  set OPENAI_API_KEY in this Space's secrets to enable inference"

    try:
        from openai import OpenAI
        client = OpenAI(api_key=OPENAI_API_KEY)
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": script_prompt}
            ],
            temperature=0.7,
            max_tokens=2000
        )
        raw_output = resp.choices[0].message.content
        # Wrap in Markdown formatting for cleaner display
        formatted = f"""
## 📽️ Video Explanation — {chain_data.get('transaction_type', 'Transaction')}

**Target Duration:** 60–90 seconds
**Visual Style:** Animated 2D with motion graphics, on-chain data overlays

---
{raw_output}

---
*✅ Generated from chain data hash: `{raw[:12]}...{raw[-4:]}`*"""
        return formatted

    except Exception as e:
        return f"⚠️  API call failed: {str(e)}"


# --- Build the Gradio interface (Blocks layout for rich Markdown output)
with gr.Blocks(title="Chain-to-Video Explainer", theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        """# ⛓️ Chain-to-Video Explainer
        Paste a **transaction hash** or **smart contract address** — get a 60–90 second animated explainer video script with visuals, voiceover, and captions.
        """
    )

    with gr.Row():
        with gr.Column(scale=2):
            inp = gr.Textbox(
                placeholder="e.g. 0x1234...abcd  or  0x1f9840a85d5aF5bf1D1762F925BDADdC4201F984",
                label="Transaction Hash / Contract Address",
                lines=2
            )
            btn = gr.Button("🎬 Generate Explainer Video", variant="primary", size="lg")
        with gr.Column(scale=3):
            out = gr.Markdown(label="Video Script & Animations", value="")

    gr.Examples(
        examples=[
            ["0x1234abcd5678efgh9012ijkl3456mnop7890qrst"],
            ["0x1f9840a85d5aF5bf1D1762F925BDADdC4201F984"],
        ],
        inputs=inp,
        fn=generate_video,
        outputs=out,
        cache_examples=False,
        label="Try these examples"
    )

    btn.click(fn=generate_video, inputs=inp, outputs=out)

if __name__ == "__main__":
    demo.launch()
# good enough
# trying
# trying
# works

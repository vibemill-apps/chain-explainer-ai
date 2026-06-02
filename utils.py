import re

# --- Simulated on-chain data extraction from a hash or address
# In a real implementation, this would query Etherscan, Covalent, or Moralis APIs.

def extract_onchain_data_from_hash(raw: str) -> dict:
    """
    Given a transaction hash or contract address, return a dict with:
      - hash (full)
      - transaction_type (guess from length / pattern)
      - chain (always Ethereum for this demo)
      - short_description (fabricated summary for demo)
      - simulated_events (list of dicts)
    If invalid, return {"error": "..."}
    """
    # Sanitize
    raw = raw.strip()
    # Basic hex validation (0x + 40 or 64 hex chars)
    if not re.match(r'^0x[0-9a-fA-F]{40,64}$', raw):
        return {"error": "Input must be a valid hex string starting with 0x (40 chars for address, 64 for transaction hash)."}

    # Determine type
    hex_body = raw[2:]  # after 0x
    tx_type = "🔗 Transaction (transfer/swap)" if len(hex_body) == 64 else "📜 Smart Contract Address"

    # Simulated on-chain context (would come from real RPC data)
    if len(hex_body) == 64:
        # Transaction
        return {
            "hash": raw,
            "transaction_type": tx_type,
            "chain": "Ethereum (mainnet)",
            "short_description": "Swap of 1,234 USDC → 0.5 ETH via Uniswap V3 pool, with ~$3.20 in fees. The transaction included a nested call to a flash loan router.",
            "simulated_events": [
                {"event": "Swap", "token_in": "USDC", "amount_in": "1,234", "token_out": "ETH", "amount_out": "0.5", "pool": "USDC/ETH 0.05%"},
                {"event": "FlashLoan", "token": "USDC", "amount": "50,000", "repay": "50,003.2"},
                {"event": "Fee", "amount": "3.20 USD"}
            ]
        }
    else:
        # Contract address
        return {
            "hash": raw,
            "transaction_type": tx_type,
            "chain": "Ethereum (mainnet)",
            "short_description": "Aave V3 lending pool contract. Allows users to deposit collateral (ETH, USDC, WBTC) and borrow against it. Total value locked: $2.1B. Active loans: 12,432.",
            "simulated_events": [
                {"event": "Deposit", "asset": "WETH", "amount": "15,234 ETH"},
                {"event": "Borrow", "asset": "USDC", "amount": "4,567,890 USDC"},
                {"event": "Liquidation", "asset": "WBTC", "amount": "2.5 WBTC"}
            ]
        }


def build_video_script_and_scenes(chain_data: dict) -> str:
    """
    Construct the user-facing prompt for the LLM to generate a video script.
    Includes scene breakdown, voiceover text, visual cues, and timing.
    """
    events_str = ""
    for ev in chain_data.get("simulated_events", []):
        event_details = " | ".join([f"{k}: {v}" for k, v in ev.items()])
        events_str += f"- {event_details}\n"

    prompt = f"""
Here is on-chain data from {chain_data['chain']}:
- **Transaction type**: {chain_data['transaction_type']}
- **Hash**: {chain_data['hash']}
- **Summary**: {chain_data['short_description']}
- **Simulated on-chain events**:
{events_str}

Please write a **60–90 second animated explainer video script** that breaks down what happened in this on-chain action. The video should:
- Be in **chronological order** as the events happened.
- Explain each step with a **voiceover script** (what the narrator says).
- Describe the **animated visuals** for each scene (e.g., tokens flowing between blocks, pool depth chart changing, wallet icons).
- Include **on-screen captions** for key numbers and jargon.
- Use **relatable analogies** for crypto newcomers (e.g., "think of this like a digital vending machine").
- End with a **takeaway** (why this matters for DeFi).

Format each scene as:
### Scene [number]: [Title]  
**Voiceover**:  
**Visuals**:  
**On-screen text**:  
**Duration**: [seconds]

Start the script with an engaging intro scene titled "The On-Chain Story".
"""
    return prompt

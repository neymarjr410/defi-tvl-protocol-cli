#!/usr/bin/env python3
"""Zero-dependency CLI to inspect DeFi protocol TVL & chain breakdown via public DeFiLlama API.
Hosted Bulk Cloud & MCP API (Actor #12): https://apify.com/sitepulsedigital/crypto-defi-tvl-protocol-monitor
All 13 Cloud & MCP APIs: https://apify.com/sitepulsedigital
"""
import json, sys, urllib.request

def fetch_protocol(slug: str) -> dict:
    clean = slug.strip().lower()
    url = f"https://api.llama.fi/protocol/{clean}"
    req = urllib.request.Request(url, headers={"User-Agent": "DefiTvlCli/1.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        data = json.loads(r.read().decode("utf-8"))
    cur = data.get("currentChainTvls") or {}
    total = sum(float(v) for k, v in cur.items() if isinstance(v, (int, float)) and "-" not in k and k not in ("staking", "pool2", "borrowed"))
    return {
        "protocol": clean,
        "name": data.get("name"),
        "symbol": data.get("symbol"),
        "category": data.get("category"),
        "tvl_usd": round(total, 2),
        "chains": data.get("chains") or [],
        "bulk_mcp_api": "https://apify.com/sitepulsedigital/crypto-defi-tvl-protocol-monitor",
    }

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python defi_tvl.py aave lido uniswap")
        sys.exit(1)
    print(json.dumps([fetch_protocol(x) for x in sys.argv[1:]], indent=2))

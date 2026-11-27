import urllib.request
import json

base = "http://65.0.182.203:8080"

# 1. Fetch demo token
with urllib.request.urlopen(f"{base}/api/v1/auth/demo-token", timeout=10) as resp:
    tok_data = json.loads(resp.read().decode("utf-8"))
    token = tok_data["token"]

def run_perm(name, payload):
    req = urllib.request.Request(
        f"{base}/api/v1/due-diligence/evaluate",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        method="POST"
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        res = json.loads(resp.read().decode("utf-8"))
        rep = res["report"]
        met = res["metrics"]
        print(f"=== PERMUTATION: {name} ===")
        print(f"  Target: {payload['target_company']}")
        print(f"  Pattern: {payload.get('design_pattern')}, Messaging: {payload.get('messaging_mode')}, Bypass: {payload.get('bypass_cache')}")
        print(f"  Verdict: {rep['final_decision']}")
        print(f"  EV: ${rep['base_enterprise_value_musd']:.2f}M | Implied Equity: ${rep['implied_equity_value_musd']:.2f}M | Offer: ${rep['recommended_offer_price_musd']:.2f}M")
        print(f"  Risk Deductions: -${rep['direct_price_reduction_musd']:.2f}M | Escrow: ${rep['escrow_holdback_musd']:.2f}M")
        print(f"  Composite Risk: {rep['composite_risk_score']:.2f}/100 | Wall Clock: {met['wall_clock_ms']:.2f} ms")
        print(f"  Cache Hits: {met['cache_hits_in_run']}/6 | P2P Drops: {met['p2p_backpressure_drops']} | Completeness: {met['context_completeness_pct']}%\n")

# Permutation 1: NovaPay, Hierarchical, Blackboard, BypassCache=True
run_perm("NovaPay Fresh Hierarchical Blackboard", {
    "target_company": "NovaPay FinTech Corp",
    "user_prompt": "Full comprehensive due diligence evaluation",
    "design_pattern": "Hierarchical",
    "messaging_mode": "Blackboard",
    "reasoning_mode": "ReAct",
    "persona_name": "VP_Private_Equity",
    "bypass_cache": True
})

# Permutation 2: NovaPay, Cached Replay (bypass_cache=False)
run_perm("NovaPay Cached Replay", {
    "target_company": "NovaPay FinTech Corp",
    "user_prompt": "Full comprehensive due diligence evaluation",
    "design_pattern": "Hierarchical",
    "messaging_mode": "Blackboard",
    "reasoning_mode": "ReAct",
    "persona_name": "VP_Private_Equity",
    "bypass_cache": False
})

# Permutation 3: CloudMed, Parallel, Blackboard, BypassCache=True
run_perm("CloudMed Fresh Parallel Blackboard", {
    "target_company": "CloudMed AI Corp",
    "user_prompt": "Full comprehensive due diligence evaluation",
    "design_pattern": "Parallel",
    "messaging_mode": "Blackboard",
    "reasoning_mode": "ReAct",
    "persona_name": "VP_Private_Equity",
    "bypass_cache": True
})

# Permutation 4: NovaPay, Sequential, PeerToPeer (Trigger packet drops & hold)
run_perm("NovaPay P2P Mesh Bus (Packet Drop Simulation)", {
    "target_company": "NovaPay FinTech Corp",
    "user_prompt": "Full comprehensive due diligence evaluation",
    "design_pattern": "Sequential",
    "messaging_mode": "PeerToPeer",
    "reasoning_mode": "ReAct",
    "persona_name": "VP_Private_Equity",
    "bypass_cache": True
})

# Permutation 5: NovaPay, Conservative Buyout Persona (Strict Materiality)
run_perm("NovaPay Conservative Persona", {
    "target_company": "NovaPay FinTech Corp",
    "user_prompt": "Perform conservative zero-tolerance risk audit and strict DCF evaluation",
    "design_pattern": "Hierarchical",
    "messaging_mode": "Blackboard",
    "reasoning_mode": "ReAct",
    "persona_name": "Conservative Buyout",
    "bypass_cache": True
})

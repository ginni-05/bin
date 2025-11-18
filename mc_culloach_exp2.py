# exp3_mcp_gates.py

def mcp_gate(x1, x2, w1, w2, thresh):
    net = w1*x1 + w2*x2
    return 1 if net >= thresh else 0

# -----------------------------
# 1) MCP AND Gate
# -----------------------------
def mcp_and(x1, x2):
    # AND → w1 = w2 = 1, threshold = 2
    return mcp_gate(x1, x2, 1, 1, 2)

# -----------------------------
# 2) MCP OR Gate
# -----------------------------
def mcp_or(x1, x2):
    # OR → w1 = w2 = 1, threshold = 1
    return mcp_gate(x1, x2, 1, 1, 1)

# -----------------------------
# 3) MCP XOR Gate (2-layer MCP model)
# -----------------------------
def mcp_xor(x1, x2):
    # Layer 1
    or_out  = mcp_or(x1, x2)     # OR gate output
    and_out = mcp_and(x1, x2)    # AND gate output
    
    # NOT(AND)
    not_and = 1 - and_out

    # Layer 2 → AND(OR, NOT(AND))
    return mcp_and(or_out, not_and)

# -----------------------------
# DEMO (Terminal Input)
# -----------------------------
if __name__ == "__main__":
    print("\n=== MCP GATES: AND / OR / XOR ===")
    x1 = int(input("Enter x1 (0/1): "))
    x2 = int(input("Enter x2 (0/1): "))

    print("\nMCP AND =", mcp_and(x1, x2))
    print("MCP OR  =", mcp_or(x1, x2))
    print("MCP XOR =", mcp_xor(x1, x2))

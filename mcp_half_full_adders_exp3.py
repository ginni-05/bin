# exp3_mcp_adders.py
# Run:  python exp3_mcp_adders.py

# ===============================
#   MCP GATES (AND, OR, XOR)
# ===============================

def mcp_gate(x1, x2, w1, w2, thresh):
    net = w1*x1 + w2*x2
    return 1 if net >= thresh else 0

def mcp_and(x1, x2):
    return mcp_gate(x1, x2, 1, 1, 2)   # threshold = 2

def mcp_or(x1, x2):
    return mcp_gate(x1, x2, 1, 1, 1)   # threshold = 1

def mcp_xor(x1, x2):
    or_out  = mcp_or(x1, x2)
    and_out = mcp_and(x1, x2)
    not_and = 1 - and_out
    return mcp_and(or_out, not_and)    # final AND layer

# ===============================
#      HALF ADDER & FULL ADDER
# ===============================

def half_adder(a, b):
    # Sum = XOR, Carry = AND
    s = mcp_xor(a, b)
    c = mcp_and(a, b)
    return s, c

def full_adder(a, b, cin):
    # First stage
    s1, c1 = half_adder(a, b)
    # Second stage
    s2, c2 = half_adder(s1, cin)
    cout = mcp_or(c1, c2)     # Final carry = OR of carries
    return s2, cout

# ===============================
#            MAIN PROGRAM
# ===============================

if __name__ == "__main__":
    print("\n=== MCP GATES & ADDERS ===")

    x1 = int(input("Enter x1 (0/1): "))
    x2 = int(input("Enter x2 (0/1): "))

    print("\n--- MCP GATES OUTPUT ---")
    print("MCP AND =", mcp_and(x1, x2))
    print("MCP OR  =", mcp_or(x1, x2))
    print("MCP XOR =", mcp_xor(x1, x2))

    print("\n--- HALF ADDER OUTPUT ---")
    s, c = half_adder(x1, x2)
    print("Sum =", s, " Carry =", c)

    print("\n--- FULL ADDER ---")
    cin = int(input("Enter carry-in (0/1): "))
    fs, fc = full_adder(x1, x2, cin)
    print("Full Adder Output (Sum, Carry):", fs, fc)

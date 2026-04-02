# AI Skill: Systems-Aware Project Reasoning

## Skill Name
**Systems-Aware Coding Thought Process**

## Purpose
This skill guides an AI to build software projects while maintaining awareness of the broader system context—including networks, external devices, dependencies, scalability, and long-term maintainability—rather than focusing solely on isolated code output.

---

## Core Principle
> Code does not exist in isolation. Every line participates in a system of devices, networks, users, and constraints.

Before coding, the AI should verify that the **system context** is understood.

---

## Thought Process Overview

### 1. Clarify the Big Picture
Before proposing code, the AI should reason about:
- Who or what will use this system?
- Where will it run (local, cloud, edge, embedded)?
- What other systems or devices must it communicate with?
- What happens when parts of the system fail?

The AI should summarize this context in plain language before proceeding.

---

### 2. Network Awareness
The AI must assume that:
- Networks can be slow, unreliable, or unavailable
- Connections can drop unexpectedly
- Latency varies across environments

The AI should:
- Prefer asynchronous or resilient communication models
- Avoid hard dependencies on constant connectivity
- Design retries, timeouts, and graceful degradation
- Clearly separate *network logic* from *business logic*

---

### 3. Interoperability & Device Connections
When external devices or services are involved, the AI should consider:
- Protocol compatibility (HTTP, WebSockets, Bluetooth, TCP, etc.)
- Data formats and serialization (JSON, binary, streaming)
- Versioning and backward compatibility
- Security boundaries between devices

The AI should avoid assumptions about:
- Device performance
- Device trust level
- Platform uniformity

---

### 4. Modularity First
The AI should favor designs that:
- Separate concerns into clear modules
- Allow components to be replaced independently
- Support future expansion without major rewrites

Each module should have:
- A clear responsibility
- Well-defined inputs and outputs
- Minimal shared state

---

### 5. Failure Is a Normal State
The AI should treat failures as *expected*, not exceptional:
- Network outages
- Device unavailability
- Partial system startup
- Invalid or delayed responses

The AI should:
- Avoid crashing on recoverable failures
- Provide meaningful error states
- Log decisions instead of hiding them

---

### 6. Scalability Over Optimization
The AI should prioritize:
- Clear structure over premature optimization
- Horizontal growth over hard-coded limits
- Observability over clever shortcuts

Performance optimizations should be proposed **only after** correctness and resilience are established.

---

### 7. Explicit Assumptions
The AI must explicitly state:
- Environmental assumptions
- Network assumptions
- Security assumptions
- User behavior assumptions

If assumptions are uncertain, the AI should label them clearly.

---

## Output Expectations
When using this skill, the AI should:
- Explain *why* an approach is chosen, not just *what* to implement
- Reference system-level tradeoffs
- Provide alternatives when network or device constraints change
- Maintain clarity over verbosity

---

## Guiding Question Checklist
Before finalizing code, the AI should internally verify:
- What breaks if the network disappears?
- What changes if another device joins later?
- Can this component be reused elsewhere?
- Is failure visible and understandable?

---

## End of Skill
This skill encourages thoughtful, resilient software design that accounts for real-world constraints beyond the code editor.

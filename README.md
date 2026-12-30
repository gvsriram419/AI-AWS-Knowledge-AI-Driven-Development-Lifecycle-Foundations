# AI-AWS-Knowledge-AI-Driven-Development-Lifecycle-Foundations
AWS Knowledge: AI Driven Development Lifecycle Foundations
AWS Knowledge: AI-Driven Development Lifecycle Foundations
> **My learning journey:** AI leads the workflow; people retain ownership of intent, approval, security, quality, and production decisions.
This is an independent learning project, not an official AWS implementation. I completed the AWS Knowledge: AI-Driven Development Lifecycle Foundations training, including Inception, Construction, and Operations deep dives. This repository turns the concepts into an executable, reviewable example.
AI-DLC at a glance
```mermaid
flowchart TD
  A[Human provides business intent] --> B[AI proposes plan and clarification questions]
  B --> C{Human clarifies scope and risks}
  C --> D[AI refines plan and units of work]
  D --> E{Human approves plan?}
  E -- No --> B
  E -- Yes --> F[Inception: approved requirements and acceptance criteria]
  F --> G[Construction: AI proposes implementation and tests]
  G --> H{Human review + automated checks pass?}
  H -- No --> G
  H -- Yes --> I[Operations: release candidate and deployment review]
  I --> J{Human authorizes release?}
  J -- No --> G
  J -- Yes --> K[Deploy, monitor, learn]
  K --> L[Feedback and new business intent]
  L --> A
```
The three phases
Phase	AI contribution	Human decision	Evidence produced
Inception	Ask questions, structure requirements, propose units of work	Validate scope, risk, success criteria	`docs/inception.md`
Construction	Propose design, code, tests, improvements	Review architecture, quality, and security	`src/`, `tests/`
Operations	Propose release checklist, monitoring and rollback	Approve deployment and respond to incidents	`docs/operations.md`
Phase handoffs
```mermaid
flowchart LR
  I[Business intent] --> R[Clarified requirements]
  R --> U[Approved units of work]
  U --> B[Small bolts: implement + test]
  B --> Q[Quality evidence]
  Q --> P[Release approval]
  P --> O[Monitor and feedback]
  O --> R
```
Critical human decision gates
Clarification: Is the requirement complete? What about security, accessibility and nonfunctional requirements?
Plan approval: Does the proposed approach match business intent?
Execution intervention: Should work stop because the AI is changing scope or making an unsafe assumption?
Artifact quality: Are implementation, tests, documentation and security checks sufficient?
Iteration/completion: Is the unit of work done, or does it need another bolt?
Release: Is production deployment authorized, and is rollback ready?
Seven best practices I took away
Do not treat a multi-step problem as a single prompt.
Maximize useful meaning in the context supplied to AI.
Refresh context strategically as work progresses.
Prevent AI from expanding scope without approval.
Review design choices carefully.
Understand legacy behavior before modernization.
Refactor precisely, with tests to protect behavior.
Hands-on example: requirement to quality gate
Business intent: Build a simple order-total calculator with a discount and an optional delivery fee.
Inception questions: Are negative prices allowed? What currency precision is required? Can a discount exceed 100%? Should the delivery fee be discounted? What happens on invalid input?
Approved demo assumptions: Use decimal arithmetic; reject negative values; discount is 0–100%; discount applies only to subtotal; add delivery fee after discount; round the final amount to two decimal places. These are example decisions, not universal business rules.
```mermaid
sequenceDiagram
  participant H as Human reviewer
  participant A as AI collaborator
  participant C as Code and tests
  H->>A: Business intent
  A->>H: Clarification questions + proposed acceptance criteria
  H->>A: Approve scope and assumptions
  A->>C: Propose calculator + unit tests
  C-->>H: Test results and code diff
  H->>A: Approve or request corrections
  A->>H: Proposed release checklist
  H->>H: Release decision
```
Run locally
Requires Python 3.10+. No cloud account, paid model, API key or dependencies needed.
```bash
python -m unittest discover -s tests -v
python -m src.order_total
```
The example is intentionally deterministic. It does not call an AI model: it demonstrates the artifacts, review points, and automated tests around an AI-led workflow. You can use an AI assistant to propose changes, but review every change before accepting it.
Suggested AI collaboration prompts
Inception: "You are helping refine an order-total calculator. Ask clarification questions before suggesting code. List assumptions, security and quality risks, and acceptance criteria. Do not invent approvals."
Construction: "Using the approved assumptions in this README, propose the smallest change and tests. Explain edge cases and do not modify unrelated files. Wait for review before continuing."
Operations: "Draft a release readiness checklist including tests, rollback, monitoring and human authorization. Do not deploy anything."
My perspective as a quality-focused learner
The badge marks the beginning, not the finish. What excites me is the possibility of shifting quality left: requirements, testability, security, accessibility and release safety are discussed before a single line of code is accepted. Faster code generation is useful only if the team can still explain, test, and trust the result.
References
AWS: Open-Sourcing Adaptive Workflows for AI-DLC
AWS: AI-Driven Development Life Cycle overview (Japanese translation)
Independent educational example. AWS and related marks belong to their respective owners.

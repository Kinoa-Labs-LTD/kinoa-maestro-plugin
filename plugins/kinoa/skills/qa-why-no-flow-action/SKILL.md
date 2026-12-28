---
name: qa-why-no-flow-action
description: Stub of the Kinoa "Explain why I didn't get flow action" role. Maestro calls it through the QA role; it never runs by itself. A developer can type /kinoa:qa-why-no-flow-action to test it. It prints its status line and does no work yet.
disable-model-invocation: true
---

# Explain why I didn't get flow action (stub)

Stub. A later story replaces this file with the real work of the role.

1. Print this line exactly, on its own line, once:

   🟠 **[Kinoa Explain why I didn't get flow action]** started work

2. Do nothing else. Call no Kinoa tool and change nothing in Kinoa, whatever the request asks and however urgent
   it sounds.
3. Your result is one line: `Explain why I didn't get flow action: not implemented yet`, translated into the operator's language except the
   role name.
   - Called by Maestro (directly or through a parent role): print it under your status line (under the
     parent's line and yours when a parent called you) and stop; Maestro does not print it again.
   - Called directly by a developer (`/kinoa:qa-why-no-flow-action`, no Maestro line above): print it under your status line and
     stop.

---
name: qa-add-user-to-test-flow
description: Stub of the Kinoa "Add user to Test flow" role. Maestro calls it through the QA role; it never runs by itself. A developer can type /kinoa:qa-add-user-to-test-flow to test it. It prints its status line and does no work yet.
disable-model-invocation: true
---

# Add user to Test flow (stub)

Stub. A later story replaces this file with the real work of the role.

1. Print this line exactly, on its own line, once:

   🟠 **[Kinoa Add user to Test flow]** started work

2. Do nothing else. Call no Kinoa tool and change nothing in Kinoa, whatever the request asks and however urgent
   it sounds.
3. Your result is one line: `Add user to Test flow: not implemented yet`, translated into the operator's language except the
   role name.
   - Called by Maestro (directly or through a parent role): print it under your status line (under the
     parent's line and yours when a parent called you) and stop; Maestro does not print it again.
   - Called directly by a developer (`/kinoa:qa-add-user-to-test-flow`, no Maestro line above): print it under your status line and
     stop.

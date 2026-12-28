---
name: qa-test-feature-config
description: Stub of the Kinoa "Test Feature configuration" role. Maestro calls it through the QA role; it never runs by itself. A developer can type /kinoa:qa-test-feature-config to test it. It prints its status line and does no work yet.
disable-model-invocation: true
---

# Test Feature configuration (stub)

Stub. A later story replaces this file with the real work of the role.

1. Print this line exactly, on its own line, once:

   🟠 **[Kinoa Test Feature configuration]** started work

2. Do nothing else. Call no Kinoa tool and change nothing in Kinoa, whatever the request asks and however urgent
   it sounds.
3. Your result is one line: `Test Feature configuration: not implemented yet`, translated into the operator's language except the
   role name.
   - Called by Maestro (directly or through a parent role): print it under your status line (under the
     parent's line and yours when a parent called you) and stop; Maestro does not print it again.
   - Called directly by a developer (`/kinoa:qa-test-feature-config`, no Maestro line above): print it under your status line and
     stop.

# Architecture

```text
+----------------------+   local JSON read    +--------------------------+
| aiguard CLI          | -------------------> | synthetic prompt file    |
+----------------------+                         +--------------------------+
          |
          v
+----------------------+   JSON decisions     +--------------------------+
| deterministic rules  | -------------------> | allow or block-review    |
+----------------------+                         +--------------------------+
```

The benchmark is intentionally model-free. It reads local JSON, applies fixed
rules, and emits decisions. There are no model APIs, network clients, secret
stores, tool calls, or automated actions.

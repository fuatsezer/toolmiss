# toolmiss

Measure how often an AI agent misses the right tool.

A **tool miss** is any call where the tool an agent used differs from the tool it should have used, including the case where it called no tool at all.

> Status: early development. The API is small and will change.

## Layout

- [`py/`](py): Python package
- [`npm/`](npm): JavaScript package

## Example

```python
from toolmiss import miss_rate, confusions

# (expected_tool, called_tool); None means the agent called no tool
pairs = [
    ("search_orders", "search_orders"),
    ("search_orders", "list_orders"),
    ("get_invoice", None),
    ("list_orders", "list_orders"),
]

miss_rate(pairs)    # 0.5
confusions(pairs)   # [(("search_orders", "list_orders"), 1), (("get_invoice", None), 1)]
```

## License

Apache-2.0

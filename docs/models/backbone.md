# Backbone

Encoder size. Bigger is slower and pays off with more training data. Omit for the default

## Example Usage

```python
from flypix.models import Backbone

# Open enum: unrecognized values are captured as UnrecognizedStr
value: Backbone = "small"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"small"`
- `"medium"`
- `"large"`
- `"xlarge"`

# Geometry

Detection boxes axis-aligned or rotated. oriented needs model_type TRANSDET. Defaults to box

## Example Usage

```python
from flypix.models import Geometry

# Open enum: unrecognized values are captured as UnrecognizedStr
value: Geometry = "box"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"box"`
- `"oriented"`

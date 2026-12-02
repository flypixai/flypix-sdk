# Role

## Example Usage

```python
from flypix.models import Role

# Open enum: unrecognized values are captured as UnrecognizedStr
value: Role = "user"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"user"`
- `"assistant"`
- `"tool"`

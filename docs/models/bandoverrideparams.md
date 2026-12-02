# BandOverrideParams


## Fields

| Field                                                            | Type                                                             | Required                                                         | Description                                                      |
| ---------------------------------------------------------------- | ---------------------------------------------------------------- | ---------------------------------------------------------------- | ---------------------------------------------------------------- |
| `normalization`                                                  | List[[models.BandNormalization](../models/bandnormalization.md)] | :heavy_minus_sign:                                               | Per-band value range stretched to 8 bits                         |
| `raster_bands`                                                   | List[*int*]                                                      | :heavy_minus_sign:                                               | 1-based raster bands fed to the model, in order                  |
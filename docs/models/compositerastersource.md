# CompositeRasterSource


## Fields

| Field                                            | Type                                             | Required                                         | Description                                      |
| ------------------------------------------------ | ------------------------------------------------ | ------------------------------------------------ | ------------------------------------------------ |
| `custom`                                         | Dict[str, *str*]                                 | :heavy_check_mark:                               | Raster ids by custom role name                   |
| `elevation_dsm`                                  | *Nullable[str]*                                  | :heavy_check_mark:                               | Surface model: the ground with what stands on it |
| `elevation_dtm`                                  | *Nullable[str]*                                  | :heavy_check_mark:                               | Terrain model: the bare ground                   |
| `multispectral`                                  | *Nullable[str]*                                  | :heavy_check_mark:                               | N/A                                              |
| `sar`                                            | *Nullable[str]*                                  | :heavy_check_mark:                               | N/A                                              |
| `thermal`                                        | *Nullable[str]*                                  | :heavy_check_mark:                               | N/A                                              |
| `type`                                           | *Literal["COMPOSITE"]*                           | :heavy_check_mark:                               | N/A                                              |
| `visual`                                         | *Nullable[str]*                                  | :heavy_check_mark:                               | N/A                                              |
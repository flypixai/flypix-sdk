# SceneRasterInput


## Fields

| Field                                                     | Type                                                      | Required                                                  | Description                                               |
| --------------------------------------------------------- | --------------------------------------------------------- | --------------------------------------------------------- | --------------------------------------------------------- |
| `channel_info`                                            | List[[models.SceneChannel](../models/scenechannel.md)]    | :heavy_minus_sign:                                        | Per-band display settings. Omit for the raster's defaults |
| `opacity`                                                 | *Optional[float]*                                         | :heavy_minus_sign:                                        | Defaults to 1, opaque                                     |
| `raster_id`                                               | *str*                                                     | :heavy_check_mark:                                        | N/A                                                       |
| `visibility`                                              | *Optional[bool]*                                          | :heavy_minus_sign:                                        | Defaults to true                                          |
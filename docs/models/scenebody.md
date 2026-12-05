# SceneBody


## Fields

| Field                                                          | Type                                                           | Required                                                       | Description                                                    |
| -------------------------------------------------------------- | -------------------------------------------------------------- | -------------------------------------------------------------- | -------------------------------------------------------------- |
| `is_locked`                                                    | *Optional[bool]*                                               | :heavy_minus_sign:                                             | Keeps the scene from being edited in the app                   |
| `name`                                                         | *Optional[str]*                                                | :heavy_minus_sign:                                             | N/A                                                            |
| `rasters`                                                      | List[[models.SceneRasterInput](../models/scenerasterinput.md)] | :heavy_check_mark:                                             | The rasters the scene shows, bottom first                      |
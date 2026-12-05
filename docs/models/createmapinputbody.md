# CreateMapInputBody


## Fields

| Field                                                  | Type                                                   | Required                                               | Description                                            |
| ------------------------------------------------------ | ------------------------------------------------------ | ------------------------------------------------------ | ------------------------------------------------------ |
| `description`                                          | *Optional[str]*                                        | :heavy_minus_sign:                                     | N/A                                                    |
| `name`                                                 | *str*                                                  | :heavy_check_mark:                                     | N/A                                                    |
| `project_id`                                           | *str*                                                  | :heavy_check_mark:                                     | N/A                                                    |
| `raster_ids`                                           | List[*str*]                                            | :heavy_minus_sign:                                     | Rasters of the project to show                         |
| `sharing`                                              | [Optional[models.MapSharing]](../models/mapsharing.md) | :heavy_minus_sign:                                     | N/A                                                    |
| `vector_ids`                                           | List[*str*]                                            | :heavy_minus_sign:                                     | Vectors of the project to show                         |
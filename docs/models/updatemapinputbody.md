# UpdateMapInputBody


## Fields

| Field                                                  | Type                                                   | Required                                               | Description                                            |
| ------------------------------------------------------ | ------------------------------------------------------ | ------------------------------------------------------ | ------------------------------------------------------ |
| `description`                                          | *Optional[str]*                                        | :heavy_minus_sign:                                     | N/A                                                    |
| `name`                                                 | *Optional[str]*                                        | :heavy_minus_sign:                                     | N/A                                                    |
| `raster_ids`                                           | List[*str*]                                            | :heavy_minus_sign:                                     | Replaces the rasters the map shows                     |
| `sharing`                                              | [Optional[models.MapSharing]](../models/mapsharing.md) | :heavy_minus_sign:                                     | N/A                                                    |
| `vector_ids`                                           | List[*str*]                                            | :heavy_minus_sign:                                     | Replaces the vectors the map shows                     |
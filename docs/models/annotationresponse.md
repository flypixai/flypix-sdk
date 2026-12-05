# AnnotationResponse


## Fields

| Field                                               | Type                                                | Required                                            | Description                                         | Example                                             |
| --------------------------------------------------- | --------------------------------------------------- | --------------------------------------------------- | --------------------------------------------------- | --------------------------------------------------- |
| `dollar_schema`                                     | *Optional[str]*                                     | :heavy_minus_sign:                                  | A URL to the JSON Schema for this object.           | https://example.com/schemas/AnnotationResponse.json |
| `annotation_id`                                     | *int*                                               | :heavy_check_mark:                                  | N/A                                                 |                                                     |
| `area`                                              | *float*                                             | :heavy_check_mark:                                  | N/A                                                 |                                                     |
| `class_id`                                          | *str*                                               | :heavy_check_mark:                                  | N/A                                                 |                                                     |
| `confidence`                                        | *float*                                             | :heavy_check_mark:                                  | N/A                                                 |                                                     |
| `polygon`                                           | *str*                                               | :heavy_check_mark:                                  | WKB of the polygon, base64-encoded, in EPSG:3857    |                                                     |
| `properties`                                        | Dict[str, *Any*]                                    | :heavy_check_mark:                                  | N/A                                                 |                                                     |
| `vector_id`                                         | *str*                                               | :heavy_check_mark:                                  | N/A                                                 |                                                     |
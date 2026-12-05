# FilesUploadFromURLRequest


## Fields

| Field                                                | Type                                                 | Required                                             | Description                                          |
| ---------------------------------------------------- | ---------------------------------------------------- | ---------------------------------------------------- | ---------------------------------------------------- |
| `tenant_id`                                          | *Optional[str]*                                      | :heavy_minus_sign:                                   | Ignored but for a check: the tenant is the API key's |
| `project_id`                                         | *str*                                                | :heavy_check_mark:                                   | N/A                                                  |
| `folder_id`                                          | *Optional[str]*                                      | :heavy_minus_sign:                                   | N/A                                                  |
| `filename`                                           | *str*                                                | :heavy_check_mark:                                   | N/A                                                  |
| `description`                                        | *Optional[str]*                                      | :heavy_minus_sign:                                   | Description of the raster the file becomes           |
| `content_length`                                     | *Optional[str]*                                      | :heavy_minus_sign:                                   | N/A                                                  |
| `file_url`                                           | *str*                                                | :heavy_check_mark:                                   | N/A                                                  |
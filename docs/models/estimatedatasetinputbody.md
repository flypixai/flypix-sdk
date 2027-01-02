# EstimateDatasetInputBody


## Fields

| Field                                                                            | Type                                                                             | Required                                                                         | Description                                                                      |
| -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| `class_ids`                                                                      | List[*str*]                                                                      | :heavy_minus_sign:                                                               | Classes of the dataset to count. Omit to count all of them; [] counts none       |
| `region_ids`                                                                     | List[*str*]                                                                      | :heavy_minus_sign:                                                               | Regions of the dataset to measure. Omit to measure all of them; [] measures none |
| `vector_ids`                                                                     | List[*str*]                                                                      | :heavy_minus_sign:                                                               | Vector layers of the dataset to count. Omit to count all of them; [] counts none |
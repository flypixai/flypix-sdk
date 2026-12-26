# DatasetRegionEstimate


## Fields

| Field                                                                                | Type                                                                                 | Required                                                                             | Description                                                                          |
| ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| `class_metrics`                                                                      | Dict[str, [models.DatasetClassMetrics](../models/datasetclassmetrics.md)]            | :heavy_check_mark:                                                                   | By class id                                                                          |
| `region_pixels`                                                                      | *int*                                                                                | :heavy_check_mark:                                                                   | N/A                                                                                  |
| `vectors`                                                                            | Dict[str, Dict[str, [models.DatasetClassMetrics](../models/datasetclassmetrics.md)]] | :heavy_check_mark:                                                                   | By vector id, then class id. A vector with nothing in the region is absent           |
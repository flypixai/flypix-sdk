# Datasets

## Overview

### Available Operations

* [create_dataset](#create_dataset) - Create dataset
* [get_datasets_for_project](#get_datasets_for_project) - List datasets for project
* [count_datasets_for_project](#count_datasets_for_project) - Count datasets for project
* [delete_dataset](#delete_dataset) - Delete dataset
* [get_dataset](#get_dataset) - Get dataset
* [update_dataset](#update_dataset) - Update dataset
* [add_dataset_rasters](#add_dataset_rasters) - Add rasters to dataset
* [remove_dataset_raster](#remove_dataset_raster) - Remove raster from dataset
* [update_dataset_raster](#update_dataset_raster) - Update dataset raster
* [update_dataset_region_statuses](#update_dataset_region_statuses) - Mark region statuses

## create_dataset

Creates a dynamic dataset in a project, from rasters (with all their vectors and regions) and the classes to train on.

### Example Usage

<!-- UsageSnippet language="python" operationID="create-dataset" method="post" path="/v2/datasets/" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.datasets.create_dataset(class_ids=[], name="<value>", project_id="<id>", raster_ids=[
        "<value 1>",
    ])

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                      | Type                                                                           | Required                                                                       | Description                                                                    |
| ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ |
| `class_ids`                                                                    | List[*str*]                                                                    | :heavy_check_mark:                                                             | Classes to train on                                                            |
| `name`                                                                         | *str*                                                                          | :heavy_check_mark:                                                             | N/A                                                                            |
| `project_id`                                                                   | *str*                                                                          | :heavy_check_mark:                                                             | N/A                                                                            |
| `raster_ids`                                                                   | List[*str*]                                                                    | :heavy_check_mark:                                                             | Rasters to train on, each with all its vectors and regions                     |
| `alpha_band`                                                                   | *Optional[int]*                                                                | :heavy_minus_sign:                                                             | 1-based band that masks out no-data pixels                                     |
| `description`                                                                  | *Optional[str]*                                                                | :heavy_minus_sign:                                                             | N/A                                                                            |
| `normalization`                                                                | List[[models.BandNormalization](../../models/bandnormalization.md)]            | :heavy_minus_sign:                                                             | Per-band value range stretched to 8 bits                                       |
| `raster_bands`                                                                 | List[*int*]                                                                    | :heavy_minus_sign:                                                             | 1-based raster bands to train on, in order, for rasters that are not 8-bit RGB |
| `retries`                                                                      | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)               | :heavy_minus_sign:                                                             | Configuration to override the default retry behavior of the client.            |

### Response

**[models.CreateDatasetResponse](../../models/createdatasetresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_datasets_for_project

Lists a project's dynamic datasets.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-datasets-for-project" method="get" path="/v2/datasets/for-project/{project_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.datasets.get_datasets_for_project(project_id="<id>", offset=0, limit=200)

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                            | Type                                                                 | Required                                                             | Description                                                          |
| -------------------------------------------------------------------- | -------------------------------------------------------------------- | -------------------------------------------------------------------- | -------------------------------------------------------------------- |
| `project_id`                                                         | *str*                                                                | :heavy_check_mark:                                                   | N/A                                                                  |
| `filter_`                                                            | *Optional[str]*                                                      | :heavy_minus_sign:                                                   | Comma-separated field:operator:value clauses, e.g. status:eq:created |
| `sort`                                                               | *Optional[str]*                                                      | :heavy_minus_sign:                                                   | Comma-separated field:asc\|desc clauses, e.g. created_at:desc        |
| `offset`                                                             | *Optional[int]*                                                      | :heavy_minus_sign:                                                   | N/A                                                                  |
| `limit`                                                              | *Optional[int]*                                                      | :heavy_minus_sign:                                                   | N/A                                                                  |
| `retries`                                                            | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)     | :heavy_minus_sign:                                                   | Configuration to override the default retry behavior of the client.  |

### Response

**[models.GetDatasetsForProjectResponse](../../models/getdatasetsforprojectresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## count_datasets_for_project

Counts what the list would return across every page, with the same filter.

### Example Usage

<!-- UsageSnippet language="python" operationID="count-datasets-for-project" method="get" path="/v2/datasets/for-project/{project_id}/count" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.datasets.count_datasets_for_project(project_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                             | Type                                                                  | Required                                                              | Description                                                           |
| --------------------------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------- |
| `project_id`                                                          | *str*                                                                 | :heavy_check_mark:                                                    | N/A                                                                   |
| `filter_`                                                             | *Optional[str]*                                                       | :heavy_minus_sign:                                                    | Comma-separated field:operator:value clauses, the same the list takes |
| `retries`                                                             | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)      | :heavy_minus_sign:                                                    | Configuration to override the default retry behavior of the client.   |

### Response

**[models.CountDatasetsForProjectResponse](../../models/countdatasetsforprojectresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## delete_dataset

Deletes a dynamic dataset. Its frozen snapshots, and its rasters, stay. This cannot be undone.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete-dataset" method="delete" path="/v2/datasets/{dataset_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.datasets.delete_dataset(dataset_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `dataset_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.DeleteDatasetResponse](../../models/deletedatasetresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_dataset

Returns one dynamic dataset.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-dataset" method="get" path="/v2/datasets/{dataset_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.datasets.get_dataset(dataset_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `dataset_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetDatasetResponse](../../models/getdatasetresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## update_dataset

Changes a dataset's name, description, classes, raster bands, alpha band or normalization; a field left out is left as it is. Fields are applied one group after another, so a failure can leave the earlier ones applied.

### Example Usage

<!-- UsageSnippet language="python" operationID="update-dataset" method="patch" path="/v2/datasets/{dataset_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.datasets.update_dataset(dataset_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                         | Type                                                                              | Required                                                                          | Description                                                                       |
| --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| `dataset_id`                                                                      | *str*                                                                             | :heavy_check_mark:                                                                | N/A                                                                               |
| `alpha_band`                                                                      | *Optional[int]*                                                                   | :heavy_minus_sign:                                                                | 1-based band that masks out no-data pixels; 0 removes it                          |
| `class_ids`                                                                       | List[*str*]                                                                       | :heavy_minus_sign:                                                                | Replaces the classes to train on                                                  |
| `description`                                                                     | *Optional[str]*                                                                   | :heavy_minus_sign:                                                                | "" removes it                                                                     |
| `name`                                                                            | *Optional[str]*                                                                   | :heavy_minus_sign:                                                                | N/A                                                                               |
| `normalization`                                                                   | List[[models.BandNormalization](../../models/bandnormalization.md)]               | :heavy_minus_sign:                                                                | Replaces the per-band value range stretched to 8 bits; [] turns normalization off |
| `raster_bands`                                                                    | List[*int*]                                                                       | :heavy_minus_sign:                                                                | Replaces the 1-based raster bands to train on, in order                           |
| `retries`                                                                         | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                  | :heavy_minus_sign:                                                                | Configuration to override the default retry behavior of the client.               |

### Response

**[models.UpdateDatasetResponse](../../models/updatedatasetresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## add_dataset_rasters

Adds rasters to a dataset, each with all or some of its vectors and regions.

### Example Usage

<!-- UsageSnippet language="python" operationID="add-dataset-rasters" method="patch" path="/v2/datasets/{dataset_id}/rasters" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.datasets.add_dataset_rasters(dataset_id="<id>", rasters=[])

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                             | Type                                                                  | Required                                                              | Description                                                           |
| --------------------------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------- |
| `dataset_id`                                                          | *str*                                                                 | :heavy_check_mark:                                                    | N/A                                                                   |
| `rasters`                                                             | List[[models.DatasetRasterInput](../../models/datasetrasterinput.md)] | :heavy_check_mark:                                                    | N/A                                                                   |
| `retries`                                                             | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)      | :heavy_minus_sign:                                                    | Configuration to override the default retry behavior of the client.   |

### Response

**[models.AddDatasetRastersResponse](../../models/adddatasetrastersresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## remove_dataset_raster

Takes a raster out of a dataset. The raster itself stays.

### Example Usage

<!-- UsageSnippet language="python" operationID="remove-dataset-raster" method="delete" path="/v2/datasets/{dataset_id}/rasters/{raster_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.datasets.remove_dataset_raster(dataset_id="<id>", raster_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `dataset_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `raster_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.RemoveDatasetRasterResponse](../../models/removedatasetrasterresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## update_dataset_raster

Replaces which vectors and regions of one of its rasters a dataset uses.

### Example Usage

<!-- UsageSnippet language="python" operationID="update-dataset-raster" method="put" path="/v2/datasets/{dataset_id}/rasters/{raster_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.datasets.update_dataset_raster(dataset_id="<id>", raster_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                             | Type                                                                                                  | Required                                                                                              | Description                                                                                           |
| ----------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| `dataset_id`                                                                                          | *str*                                                                                                 | :heavy_check_mark:                                                                                    | N/A                                                                                                   |
| `raster_id`                                                                                           | *str*                                                                                                 | :heavy_check_mark:                                                                                    | N/A                                                                                                   |
| `region_ids`                                                                                          | List[*str*]                                                                                           | :heavy_minus_sign:                                                                                    | Regions of the raster to use. Omit to use all of them, including ones added later; [] uses none       |
| `vector_ids`                                                                                          | List[*str*]                                                                                           | :heavy_minus_sign:                                                                                    | Vector layers of the raster to use. Omit to use all of them, including ones added later; [] uses none |
| `retries`                                                                                             | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                      | :heavy_minus_sign:                                                                                    | Configuration to override the default retry behavior of the client.                                   |

### Response

**[models.UpdateDatasetRasterResponse](../../models/updatedatasetrasterresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## update_dataset_region_statuses

Sets the review status of regions in a dataset: pending, done, reviewed or changes_requested. A region left out keeps its status; one never marked is pending.

### Example Usage

<!-- UsageSnippet language="python" operationID="update-dataset-region-statuses" method="patch" path="/v2/datasets/{dataset_id}/region-statuses" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.datasets.update_dataset_region_statuses(dataset_id="<id>", statuses=[])

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `dataset_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `statuses`                                                          | List[[models.RegionStatusInput](../../models/regionstatusinput.md)] | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.UpdateDatasetRegionStatusesResponse](../../models/updatedatasetregionstatusesresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |
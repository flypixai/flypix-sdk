# FrozenDatasets

## Overview

### Available Operations

* [get_frozen_datasets_for_project](#get_frozen_datasets_for_project) - List frozen datasets for project
* [count_frozen_datasets_for_project](#count_frozen_datasets_for_project) - Count frozen datasets for project
* [delete_frozen_dataset](#delete_frozen_dataset) - Delete frozen dataset
* [get_frozen_dataset](#get_frozen_dataset) - Get frozen dataset
* [freeze_dataset](#freeze_dataset) - Freeze dataset

## get_frozen_datasets_for_project

Lists a project's frozen datasets.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-frozen-datasets-for-project" method="get" path="/v2/datasets/frozen/for-project/{project_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.frozen_datasets.get_frozen_datasets_for_project(project_id="<id>", offset=0, limit=200)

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

**[models.GetFrozenDatasetsForProjectResponse](../../models/getfrozendatasetsforprojectresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## count_frozen_datasets_for_project

Counts what the list would return across every page, with the same filter.

### Example Usage

<!-- UsageSnippet language="python" operationID="count-frozen-datasets-for-project" method="get" path="/v2/datasets/frozen/for-project/{project_id}/count" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.frozen_datasets.count_frozen_datasets_for_project(project_id="<id>")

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

**[models.CountFrozenDatasetsForProjectResponse](../../models/countfrozendatasetsforprojectresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## delete_frozen_dataset

Deletes a frozen dataset. This cannot be undone.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete-frozen-dataset" method="delete" path="/v2/datasets/frozen/{dataset_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.frozen_datasets.delete_frozen_dataset(dataset_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `dataset_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.DeleteFrozenDatasetResponse](../../models/deletefrozendatasetresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_frozen_dataset

Returns one frozen dataset.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-frozen-dataset" method="get" path="/v2/datasets/frozen/{dataset_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.frozen_datasets.get_frozen_dataset(dataset_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `dataset_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetFrozenDatasetResponse](../../models/getfrozendatasetresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## freeze_dataset

Snapshots a dynamic dataset into a frozen one and exports it; the frozen dataset's `export_file_id` downloads through the file download link. The dynamic dataset stays editable.

### Example Usage

<!-- UsageSnippet language="python" operationID="freeze-dataset" method="post" path="/v2/datasets/{dataset_id}/freeze" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.frozen_datasets.freeze_dataset(dataset_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `dataset_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `class_ids`                                                         | List[*str*]                                                         | :heavy_minus_sign:                                                  | Classes to keep. Defaults to the dataset's                          |
| `description`                                                       | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | Defaults to the dataset's                                           |
| `name`                                                              | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | Defaults to the dataset's                                           |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.FreezeDatasetResponse](../../models/freezedatasetresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |
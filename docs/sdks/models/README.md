# Models

## Overview

### Available Operations

* [apply_change_detection](#apply_change_detection) - Apply change detection
* [estimate_change_detection](#estimate_change_detection) - Estimate change detection cost
* [get_models_for_project](#get_models_for_project) - List project models
* [count_models_for_project](#count_models_for_project) - Count models for project
* [get_models_for_tenant](#get_models_for_tenant) - List tenant models
* [count_models_for_tenant](#count_models_for_tenant) - Count models for tenant
* [~~get_models_for_tenant_by_tenant_id~~](#get_models_for_tenant_by_tenant_id) - List tenant models :warning: **Deprecated**
* [get_models_by_ids](#get_models_by_ids) - Get models by ids
* [get_official_models](#get_official_models) - List official models
* [delete_model](#delete_model) - Delete model
* [get_model](#get_model) - Get model
* [apply_model_on_raster](#apply_model_on_raster) - Apply model to raster
* [estimate_model_application_on_file](#estimate_model_application_on_file) - Estimate model application cost
* [get_model_classes](#get_model_classes) - Get model classes

## apply_change_detection

Triggers asynchronous change-detection inference between two rasters. Returns 402 if the estimated cost exceeds the tenant's balance, unless its subscription grants unlimited credits.

### Example Usage

<!-- UsageSnippet language="python" operationID="apply-change-detection" method="post" path="/v2/models/change-detection/apply" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.models.apply_change_detection(raster_id_a="<value>", raster_id_b="<value>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                 | Type                                                                                                                                                      | Required                                                                                                                                                  | Description                                                                                                                                               |
| --------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `raster_id_a`                                                                                                                                             | *str*                                                                                                                                                     | :heavy_check_mark:                                                                                                                                        | The earlier raster. The cost follows its pixels                                                                                                           |
| `raster_id_b`                                                                                                                                             | *str*                                                                                                                                                     | :heavy_check_mark:                                                                                                                                        | The later raster                                                                                                                                          |
| `mode`                                                                                                                                                    | [Optional[models.Mode]](../../models/mode.md)                                                                                                             | :heavy_minus_sign:                                                                                                                                        | Detect changed objects (sized by size_profiles), changed areas, or both. Defaults to objects                                                              |
| `normalization`                                                                                                                                           | List[[models.BandNormalization](../../models/bandnormalization.md)]                                                                                       | :heavy_minus_sign:                                                                                                                                        | Per-band value range stretched to 8 bits, applied to both rasters. When omitted, non-8-bit rasters are stretched over their measured 2nd-98th percentiles |
| `raster_bands`                                                                                                                                            | List[*int*]                                                                                                                                               | :heavy_minus_sign:                                                                                                                                        | 1-based bands of both rasters fed to the model, in order, for rasters that are not 8-bit RGB                                                              |
| `region_ids`                                                                                                                                              | List[*str*]                                                                                                                                               | :heavy_minus_sign:                                                                                                                                        | Regions of raster A to look inside, paying only for their pixels. Omit for the whole raster                                                               |
| `size_profiles`                                                                                                                                           | List[[models.SizeProfile](../../models/sizeprofile.md)]                                                                                                   | :heavy_minus_sign:                                                                                                                                        | Sizes of the objects to detect. Defaults to every size. Not allowed with mode areas, which detects no objects                                             |
| `retries`                                                                                                                                                 | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                          | :heavy_minus_sign:                                                                                                                                        | Configuration to override the default retry behavior of the client.                                                                                       |

### Response

**[models.ApplyChangeDetectionResponse](../../models/applychangedetectionresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## estimate_change_detection

Calculates the credit cost of change detection between two rasters, without triggering it. The cost follows raster A's pixels, or only those of `region_ids` when given.

### Example Usage

<!-- UsageSnippet language="python" operationID="estimate-change-detection" method="post" path="/v2/models/change-detection/apply/estimate" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.models.estimate_change_detection(raster_id_a="<value>", raster_id_b="<value>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                 | Type                                                                                                                                                      | Required                                                                                                                                                  | Description                                                                                                                                               |
| --------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `raster_id_a`                                                                                                                                             | *str*                                                                                                                                                     | :heavy_check_mark:                                                                                                                                        | The earlier raster. The cost follows its pixels                                                                                                           |
| `raster_id_b`                                                                                                                                             | *str*                                                                                                                                                     | :heavy_check_mark:                                                                                                                                        | The later raster                                                                                                                                          |
| `mode`                                                                                                                                                    | [Optional[models.Mode]](../../models/mode.md)                                                                                                             | :heavy_minus_sign:                                                                                                                                        | Detect changed objects (sized by size_profiles), changed areas, or both. Defaults to objects                                                              |
| `normalization`                                                                                                                                           | List[[models.BandNormalization](../../models/bandnormalization.md)]                                                                                       | :heavy_minus_sign:                                                                                                                                        | Per-band value range stretched to 8 bits, applied to both rasters. When omitted, non-8-bit rasters are stretched over their measured 2nd-98th percentiles |
| `raster_bands`                                                                                                                                            | List[*int*]                                                                                                                                               | :heavy_minus_sign:                                                                                                                                        | 1-based bands of both rasters fed to the model, in order, for rasters that are not 8-bit RGB                                                              |
| `region_ids`                                                                                                                                              | List[*str*]                                                                                                                                               | :heavy_minus_sign:                                                                                                                                        | Regions of raster A to look inside, paying only for their pixels. Omit for the whole raster                                                               |
| `size_profiles`                                                                                                                                           | List[[models.SizeProfile](../../models/sizeprofile.md)]                                                                                                   | :heavy_minus_sign:                                                                                                                                        | Sizes of the objects to detect. Defaults to every size. Not allowed with mode areas, which detects no objects                                             |
| `retries`                                                                                                                                                 | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                          | :heavy_minus_sign:                                                                                                                                        | Configuration to override the default retry behavior of the client.                                                                                       |

### Response

**[models.EstimateChangeDetectionResponse](../../models/estimatechangedetectionresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_models_for_project

Lists the models available to be applied on any file in a project.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-models-for-project" method="get" path="/v2/models/for-project/{project_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.models.get_models_for_project(project_id="<id>", offset=0, limit=200)

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `project_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `filter_`                                                           | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | Comma-separated field:operator:value clauses, e.g. status:eq:FAILED |
| `sort`                                                              | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | Comma-separated field:asc\|desc clauses, e.g. created_at:desc       |
| `offset`                                                            | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `limit`                                                             | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetModelsForProjectResponse](../../models/getmodelsforprojectresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## count_models_for_project

Counts what the list would return across every page, with the same filter.

### Example Usage

<!-- UsageSnippet language="python" operationID="count-models-for-project" method="get" path="/v2/models/for-project/{project_id}/count" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.models.count_models_for_project(project_id="<id>")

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

**[models.CountModelsForProjectResponse](../../models/countmodelsforprojectresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_models_for_tenant

Lists the models available in the API key's tenant.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-models-for-tenant" method="get" path="/v2/models/for-tenant" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.models.get_models_for_tenant(offset=0, limit=200)

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `filter_`                                                           | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | Comma-separated field:operator:value clauses, e.g. status:eq:FAILED |
| `sort`                                                              | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | Comma-separated field:asc\|desc clauses, e.g. created_at:desc       |
| `offset`                                                            | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `limit`                                                             | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetModelsForTenantResponse](../../models/getmodelsfortenantresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## count_models_for_tenant

Counts what the list would return across every page, with the same filter.

### Example Usage

<!-- UsageSnippet language="python" operationID="count-models-for-tenant" method="get" path="/v2/models/for-tenant/count" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.models.count_models_for_tenant()

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                             | Type                                                                  | Required                                                              | Description                                                           |
| --------------------------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------- |
| `filter_`                                                             | *Optional[str]*                                                       | :heavy_minus_sign:                                                    | Comma-separated field:operator:value clauses, the same the list takes |
| `retries`                                                             | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)      | :heavy_minus_sign:                                                    | Configuration to override the default retry behavior of the client.   |

### Response

**[models.CountModelsForTenantResponse](../../models/countmodelsfortenantresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## ~~get_models_for_tenant_by_tenant_id~~

Lists the models available in the API key's tenant. Deprecated: use `/v2/models/for-tenant`, which takes the tenant from the API key.

> :warning: **DEPRECATED**: This will be removed in a future release, please migrate away from it as soon as possible.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-models-for-tenant-by-tenant-id" method="get" path="/v2/models/for-tenant/{tenant_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.models.get_models_for_tenant_by_tenant_id(tenant_id="<id>", offset=0, limit=200)

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `tenant_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | The API key's tenant                                                |
| `filter_`                                                           | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | Comma-separated field:operator:value clauses, e.g. status:eq:FAILED |
| `sort`                                                              | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | Comma-separated field:asc\|desc clauses, e.g. created_at:desc       |
| `offset`                                                            | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `limit`                                                             | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetModelsForTenantByTenantIDResponse](../../models/getmodelsfortenantbytenantidresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_models_by_ids

Returns the models matching the given ids, in one call.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-models-by-ids" method="post" path="/v2/models/get-by-ids" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.models.get_models_by_ids(request=[
        "<value 1>",
        "<value 2>",
        "<value 3>",
    ])

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `request`                                                           | [List[str]](../../models/.md)                                       | :heavy_check_mark:                                                  | The request object to use for the request.                          |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetModelsByIdsResponse](../../models/getmodelsbyidsresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_official_models

Lists official models, available to be applied on any file in any project.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-official-models" method="get" path="/v2/models/official" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.models.get_official_models()

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetOfficialModelsResponse](../../models/getofficialmodelsresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## delete_model

Deletes an already-trained model. This cannot be undone.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete-model" method="delete" path="/v2/models/{model_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.models.delete_model(model_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `model_id`                                                          | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.DeleteModelResponse](../../models/deletemodelresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_model

Returns one model.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-model" method="get" path="/v2/models/{model_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.models.get_model(model_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `model_id`                                                          | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetModelResponse](../../models/getmodelresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## apply_model_on_raster

Triggers asynchronous inference of a model on a raster, or only inside some of its regions. `orion` as the model id finds objects like an example one, with no trained model. Returns 402 if the estimated cost exceeds the tenant's balance, unless its subscription grants unlimited credits.

### Example Usage

<!-- UsageSnippet language="python" operationID="apply-model-on-raster" method="post" path="/v2/models/{model_id}/apply" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.models.apply_model_on_raster(model_id="<id>", raster_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                   | Type                                                                                                        | Required                                                                                                    | Description                                                                                                 |
| ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| `model_id`                                                                                                  | *str*                                                                                                       | :heavy_check_mark:                                                                                          | A model id, or "orion" to find objects like an example one with no trained model                            |
| `raster_id`                                                                                                 | *str*                                                                                                       | :heavy_check_mark:                                                                                          | N/A                                                                                                         |
| `inference_params`                                                                                          | [Optional[models.InferenceParams]](../../models/inferenceparams.md)                                         | :heavy_minus_sign:                                                                                          | N/A                                                                                                         |
| `region_ids`                                                                                                | List[*str*]                                                                                                 | :heavy_minus_sign:                                                                                          | Run only inside these regions of the raster, and pay only for their pixels. Omit to run on the whole raster |
| `retries`                                                                                                   | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                            | :heavy_minus_sign:                                                                                          | Configuration to override the default retry behavior of the client.                                         |

### Response

**[models.ApplyModelOnRasterResponse](../../models/applymodelonrasterresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## estimate_model_application_on_file

Calculates the credit cost to apply a model on a raster, without triggering it. Takes the same body as applying it.

### Example Usage

<!-- UsageSnippet language="python" operationID="estimate-model-application-on-file" method="post" path="/v2/models/{model_id}/apply/estimate" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.models.estimate_model_application_on_file(model_id="<id>", raster_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                   | Type                                                                                                        | Required                                                                                                    | Description                                                                                                 |
| ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| `model_id`                                                                                                  | *str*                                                                                                       | :heavy_check_mark:                                                                                          | A model id, or "orion"                                                                                      |
| `raster_id`                                                                                                 | *str*                                                                                                       | :heavy_check_mark:                                                                                          | N/A                                                                                                         |
| `inference_params`                                                                                          | [Optional[models.InferenceParams]](../../models/inferenceparams.md)                                         | :heavy_minus_sign:                                                                                          | N/A                                                                                                         |
| `region_ids`                                                                                                | List[*str*]                                                                                                 | :heavy_minus_sign:                                                                                          | Run only inside these regions of the raster, and pay only for their pixels. Omit to run on the whole raster |
| `retries`                                                                                                   | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                            | :heavy_minus_sign:                                                                                          | Configuration to override the default retry behavior of the client.                                         |

### Response

**[models.EstimateModelApplicationOnFileResponse](../../models/estimatemodelapplicationonfileresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_model_classes

Returns the classes a model produces, which applying it creates in the raster's project when missing.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-model-classes" method="get" path="/v2/models/{model_id}/classes" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.models.get_model_classes(model_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `model_id`                                                          | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetModelClassesResponse](../../models/getmodelclassesresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |
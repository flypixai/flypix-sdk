# Rasters

## Overview

### Available Operations

* [create_external_raster](#create_external_raster) - Add external imagery
* [get_rasters_for_project](#get_rasters_for_project) - List project rasters
* [count_rasters_for_project](#count_rasters_for_project) - Count rasters for project
* [get_project_raster_tree](#get_project_raster_tree) - Get project raster tree
* [get_rasters_for_tenant](#get_rasters_for_tenant) - List tenant rasters
* [count_rasters_for_tenant](#count_rasters_for_tenant) - Count rasters for tenant
* [~~get_rasters_for_tenant_by_tenant_id~~](#get_rasters_for_tenant_by_tenant_id) - List tenant rasters :warning: **Deprecated**
* [get_rasters_by_ids](#get_rasters_by_ids) - Get rasters by ids
* [delete_raster](#delete_raster) - Delete raster
* [get_raster](#get_raster) - Get raster details
* [update_raster](#update_raster) - Update raster
* [copy_raster](#copy_raster) - Copy raster
* [move_raster](#move_raster) - Move raster
* [get_raster_progress](#get_raster_progress) - Get raster processing progress

## create_external_raster

Adds imagery served from elsewhere as a raster: a layer of a WMTS server (`type` WMTS, with `layer`), or a Cloud-Optimized GeoTIFF reachable at a URL (`type` EXTERNAL_COG). It is read from there, never copied, and needs no processing. A local or downloadable file is uploaded instead, with upload-file or upload-file-from-url.

### Example Usage

<!-- UsageSnippet language="python" operationID="create-external-raster" method="post" path="/v2/rasters/external" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.rasters.create_external_raster(name="<value>", project_id="<id>", type_="EXTERNAL_COG", url="https://apprehensive-flat.org")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                     | Type                                                                                          | Required                                                                                      | Description                                                                                   |
| --------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| `name`                                                                                        | *str*                                                                                         | :heavy_check_mark:                                                                            | Needs an extension, e.g. orthophoto.tif                                                       |
| `project_id`                                                                                  | *str*                                                                                         | :heavy_check_mark:                                                                            | N/A                                                                                           |
| `type_`                                                                                       | [models.CreateExternalRasterInputBodyType](../../models/createexternalrasterinputbodytype.md) | :heavy_check_mark:                                                                            | WMTS: a layer of a WMTS server. EXTERNAL_COG: a Cloud-Optimized GeoTIFF                       |
| `url`                                                                                         | *str*                                                                                         | :heavy_check_mark:                                                                            | The WMTS server's capabilities URL, or the COG's URL                                          |
| `capture_date`                                                                                | [date](https://docs.python.org/3/library/datetime.html#date-objects)                          | :heavy_minus_sign:                                                                            | When the imagery was captured, as an RFC 3339 date-time                                       |
| `description`                                                                                 | *Optional[str]*                                                                               | :heavy_minus_sign:                                                                            | N/A                                                                                           |
| `folder_id`                                                                                   | *Optional[str]*                                                                               | :heavy_minus_sign:                                                                            | Omit for the project's root                                                                   |
| `layer`                                                                                       | *Optional[str]*                                                                               | :heavy_minus_sign:                                                                            | The WMTS layer to show. Required with type WMTS, refused with EXTERNAL_COG                    |
| `retries`                                                                                     | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                              | :heavy_minus_sign:                                                                            | Configuration to override the default retry behavior of the client.                           |

### Response

**[models.CreateExternalRasterResponse](../../models/createexternalrasterresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_rasters_for_project

Lists the rasters in a project, optionally scoped to a single folder via `folder_id` ("root", a folder UUID, or omitted for all).

### Example Usage

<!-- UsageSnippet language="python" operationID="get-rasters-for-project" method="get" path="/v2/rasters/for-project/{project_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.rasters.get_rasters_for_project(project_id="<id>", offset=0, limit=200)

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                       | Type                                                                                            | Required                                                                                        | Description                                                                                     |
| ----------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| `project_id`                                                                                    | *str*                                                                                           | :heavy_check_mark:                                                                              | N/A                                                                                             |
| `folder_id`                                                                                     | *Optional[str]*                                                                                 | :heavy_minus_sign:                                                                              | A specific folder UUID or "root". Omit to list all rasters in the project regardless of folder. |
| `filter_`                                                                                       | *Optional[str]*                                                                                 | :heavy_minus_sign:                                                                              | Comma-separated field:operator:value clauses, e.g. status:eq:FAILED                             |
| `sort`                                                                                          | *Optional[str]*                                                                                 | :heavy_minus_sign:                                                                              | Comma-separated field:asc\|desc clauses, e.g. created_at:desc                                   |
| `offset`                                                                                        | *Optional[int]*                                                                                 | :heavy_minus_sign:                                                                              | N/A                                                                                             |
| `limit`                                                                                         | *Optional[int]*                                                                                 | :heavy_minus_sign:                                                                              | N/A                                                                                             |
| `expand`                                                                                        | List[[models.GetRastersForProjectExpand](../../models/getrastersforprojectexpand.md)]           | :heavy_minus_sign:                                                                              | Embed the raster's files in each raster's expanded field, comma-separated                       |
| `retries`                                                                                       | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                | :heavy_minus_sign:                                                                              | Configuration to override the default retry behavior of the client.                             |

### Response

**[models.GetRastersForProjectResponse](../../models/getrastersforprojectresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## count_rasters_for_project

Counts what the list would return across every page, with the same filter. Counts every folder of the project.

### Example Usage

<!-- UsageSnippet language="python" operationID="count-rasters-for-project" method="get" path="/v2/rasters/for-project/{project_id}/count" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.rasters.count_rasters_for_project(project_id="<id>")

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

**[models.CountRastersForProjectResponse](../../models/countrastersforprojectresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_project_raster_tree

Returns a project's full folder structure with the raster ids in each folder, in one call — used to build breadcrumbs/navigation without a separate listing call.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-project-raster-tree" method="get" path="/v2/rasters/for-project/{project_id}/tree" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.rasters.get_project_raster_tree(project_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `project_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetProjectRasterTreeResponse](../../models/getprojectrastertreeresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_rasters_for_tenant

Lists the rasters in the API key's tenant.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-rasters-for-tenant" method="get" path="/v2/rasters/for-tenant" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.rasters.get_rasters_for_tenant(offset=0, limit=200)

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                           | Type                                                                                | Required                                                                            | Description                                                                         |
| ----------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| `filter_`                                                                           | *Optional[str]*                                                                     | :heavy_minus_sign:                                                                  | Comma-separated field:operator:value clauses, e.g. status:eq:FAILED                 |
| `sort`                                                                              | *Optional[str]*                                                                     | :heavy_minus_sign:                                                                  | Comma-separated field:asc\|desc clauses, e.g. created_at:desc                       |
| `offset`                                                                            | *Optional[int]*                                                                     | :heavy_minus_sign:                                                                  | N/A                                                                                 |
| `limit`                                                                             | *Optional[int]*                                                                     | :heavy_minus_sign:                                                                  | N/A                                                                                 |
| `expand`                                                                            | List[[models.GetRastersForTenantExpand](../../models/getrastersfortenantexpand.md)] | :heavy_minus_sign:                                                                  | Embed the raster's files in each raster's expanded field, comma-separated           |
| `retries`                                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                    | :heavy_minus_sign:                                                                  | Configuration to override the default retry behavior of the client.                 |

### Response

**[models.GetRastersForTenantResponse](../../models/getrastersfortenantresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## count_rasters_for_tenant

Counts what the list would return across every page, with the same filter.

### Example Usage

<!-- UsageSnippet language="python" operationID="count-rasters-for-tenant" method="get" path="/v2/rasters/for-tenant/count" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.rasters.count_rasters_for_tenant()

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                             | Type                                                                  | Required                                                              | Description                                                           |
| --------------------------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------- |
| `filter_`                                                             | *Optional[str]*                                                       | :heavy_minus_sign:                                                    | Comma-separated field:operator:value clauses, the same the list takes |
| `retries`                                                             | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)      | :heavy_minus_sign:                                                    | Configuration to override the default retry behavior of the client.   |

### Response

**[models.CountRastersForTenantResponse](../../models/countrastersfortenantresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## ~~get_rasters_for_tenant_by_tenant_id~~

Lists the rasters in the API key's tenant. Deprecated: use `/v2/rasters/for-tenant`, which takes the tenant from the API key.

> :warning: **DEPRECATED**: This will be removed in a future release, please migrate away from it as soon as possible.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-rasters-for-tenant-by-tenant-id" method="get" path="/v2/rasters/for-tenant/{tenant_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.rasters.get_rasters_for_tenant_by_tenant_id(tenant_id="<id>", offset=0, limit=200)

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                               | Type                                                                                                    | Required                                                                                                | Description                                                                                             |
| ------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| `tenant_id`                                                                                             | *str*                                                                                                   | :heavy_check_mark:                                                                                      | The API key's tenant                                                                                    |
| `filter_`                                                                                               | *Optional[str]*                                                                                         | :heavy_minus_sign:                                                                                      | Comma-separated field:operator:value clauses, e.g. status:eq:FAILED                                     |
| `sort`                                                                                                  | *Optional[str]*                                                                                         | :heavy_minus_sign:                                                                                      | Comma-separated field:asc\|desc clauses, e.g. created_at:desc                                           |
| `offset`                                                                                                | *Optional[int]*                                                                                         | :heavy_minus_sign:                                                                                      | N/A                                                                                                     |
| `limit`                                                                                                 | *Optional[int]*                                                                                         | :heavy_minus_sign:                                                                                      | N/A                                                                                                     |
| `expand`                                                                                                | List[[models.GetRastersForTenantByTenantIDExpand](../../models/getrastersfortenantbytenantidexpand.md)] | :heavy_minus_sign:                                                                                      | Embed the raster's files in each raster's expanded field, comma-separated                               |
| `retries`                                                                                               | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                        | :heavy_minus_sign:                                                                                      | Configuration to override the default retry behavior of the client.                                     |

### Response

**[models.GetRastersForTenantByTenantIDResponse](../../models/getrastersfortenantbytenantidresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_rasters_by_ids

Returns the rasters matching the given ids, in one call.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-rasters-by-ids" method="post" path="/v2/rasters/get-by-ids" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.rasters.get_rasters_by_ids(request=[
        "<value 1>",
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

**[models.GetRastersByIdsResponse](../../models/getrastersbyidsresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## delete_raster

Deletes a raster, cascading to its backing file if it has one. This cannot be undone.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete-raster" method="delete" path="/v2/rasters/{raster_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.rasters.delete_raster(raster_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `raster_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.DeleteRasterResponse](../../models/deleterasterresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_raster

Returns a raster's details, by id.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-raster" method="get" path="/v2/rasters/{raster_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.rasters.get_raster(raster_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `raster_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetRasterResponse](../../models/getrasterresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## update_raster

Changes a raster's name, description and/or when its imagery was captured. A field left out is left as it is; a null `capture_date` clears it.

### Example Usage

<!-- UsageSnippet language="python" operationID="update-raster" method="patch" path="/v2/rasters/{raster_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.rasters.update_raster(raster_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                               | Type                                                                    | Required                                                                | Description                                                             |
| ----------------------------------------------------------------------- | ----------------------------------------------------------------------- | ----------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| `raster_id`                                                             | *str*                                                                   | :heavy_check_mark:                                                      | N/A                                                                     |
| `capture_date`                                                          | [date](https://docs.python.org/3/library/datetime.html#date-objects)    | :heavy_minus_sign:                                                      | When the imagery was captured, as an RFC 3339 date-time. Null clears it |
| `description`                                                           | *Optional[str]*                                                         | :heavy_minus_sign:                                                      | N/A                                                                     |
| `name`                                                                  | *Optional[str]*                                                         | :heavy_minus_sign:                                                      | N/A                                                                     |
| `retries`                                                               | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)        | :heavy_minus_sign:                                                      | Configuration to override the default retry behavior of the client.     |

### Response

**[models.UpdateRasterResponse](../../models/updaterasterresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## copy_raster

Copies a raster, its files and its vectors into a project of the tenant or a folder, returning the copy. The files are copied in the background. An uploaded raster must have finished processing (409 otherwise).

### Example Usage

<!-- UsageSnippet language="python" operationID="copy-raster" method="post" path="/v2/rasters/{raster_id}/copy" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.rasters.copy_raster(raster_id="<id>", project_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `raster_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `project_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `folder_id`                                                         | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | A folder of the project. Omit for the project's root                |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.CopyRasterResponse](../../models/copyrasterresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## move_raster

Moves a raster, with its vectors, to another project of the tenant or another folder. Needs the right to edit it where it is and to create rasters where it goes.

### Example Usage

<!-- UsageSnippet language="python" operationID="move-raster" method="patch" path="/v2/rasters/{raster_id}/move" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.rasters.move_raster(raster_id="<id>", project_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `raster_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `project_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `folder_id`                                                         | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | A folder of the project. Omit for the project's root                |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.MoveRasterResponse](../../models/moverasterresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_raster_progress

Returns how far a raster's processing is, as a percentage, with the error when it failed. Poll it after an upload until the raster is ready.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-raster-progress" method="get" path="/v2/rasters/{raster_id}/progress" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.rasters.get_raster_progress(raster_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `raster_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetRasterProgressResponse](../../models/getrasterprogressresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |
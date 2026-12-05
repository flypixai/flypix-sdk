# Vectors

## Overview

### Available Operations

* [create_empty_vector](#create_empty_vector) - Create empty vector layer
* [get_annotations_by_ids](#get_annotations_by_ids) - Get annotations by IDs
* [get_annotation_preview](#get_annotation_preview) - Get annotation preview
* [get_classes_for_project](#get_classes_for_project) - List project classes
* [get_vectors_for_raster](#get_vectors_for_raster) - List raster vector layers
* [get_vectors_by_ids](#get_vectors_by_ids) - Get vector layers by ids
* [create_class_in_project](#create_class_in_project) - Create project class
* [delete_class_in_project](#delete_class_in_project) - Delete class
* [update_class_in_project](#update_class_in_project) - Update class
* [delete_vector](#delete_vector) - Delete vector
* [delete_annotations_in_vector](#delete_annotations_in_vector) - Delete annotations
* [create_annotations_in_vector](#create_annotations_in_vector) - Create annotations in a vector
* [update_annotations_class](#update_annotations_class) - Change annotations class
* [update_annotations_properties](#update_annotations_properties) - Update annotations properties
* [undelete_annotations](#undelete_annotations) - Undelete annotations
* [update_annotation_geometry](#update_annotation_geometry) - Edit annotation geometry
* [copy_vector](#copy_vector) - Copy vector
* [get_vector_features](#get_vector_features) - List vector annotations
* [merge_vectors](#merge_vectors) - Merge vectors
* [move_vector](#move_vector) - Move vector
* [rename_vector](#rename_vector) - Rename vector
* [upload_geojson](#upload_geojson) - Upload GeoJSON annotations
* [upload_geopkg](#upload_geopkg) - Upload GeoPackage annotations
* [upload_shapefile](#upload_shapefile) - Upload Shapefile annotations

## create_empty_vector

Creates a new empty vector layer on a raster, ready to receive annotations.

### Example Usage

<!-- UsageSnippet language="python" operationID="create-empty-vector" method="post" path="/v2/vectors/" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.create_empty_vector(raster_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `raster_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `name`                                                              | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.CreateEmptyVectorResponse](../../models/createemptyvectorresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_annotations_by_ids

Returns the annotations matching the given ids among the caller's tenant's, in one call, whichever vectors they are in, with their class, geometry, confidence, area and properties.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-annotations-by-ids" method="post" path="/v2/vectors/annotations/get-by-ids" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.get_annotations_by_ids(request=[
        405729,
    ])

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `request`                                                           | [List[int]](../../models/.md)                                       | :heavy_check_mark:                                                  | The request object to use for the request.                          |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetAnnotationsByIdsResponse](../../models/getannotationsbyidsresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_annotation_preview

Returns a PNG of an annotation, drawn in its class color over a crop of its raster.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-annotation-preview" method="get" path="/v2/vectors/annotations/{annotation_id}/preview" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.get_annotation_preview(annotation_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                            | Type                                                                                 | Required                                                                             | Description                                                                          |
| ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| `annotation_id`                                                                      | *str*                                                                                | :heavy_check_mark:                                                                   | N/A                                                                                  |
| `annotation_coverage`                                                                | *Optional[float]*                                                                    | :heavy_minus_sign:                                                                   | Share of the preview's area taken by the annotation's bounding box. Defaults to 0.7. |
| `preview_size_px`                                                                    | *Optional[int]*                                                                      | :heavy_minus_sign:                                                                   | Longest side of the preview, in pixels. Defaults to 512.                             |
| `retries`                                                                            | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                     | :heavy_minus_sign:                                                                   | Configuration to override the default retry behavior of the client.                  |

### Response

**[models.GetAnnotationPreviewResponse](../../models/getannotationpreviewresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_classes_for_project

Lists the classes for a project.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-classes-for-project" method="get" path="/v2/vectors/classes/for-project/{project_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.get_classes_for_project(project_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `project_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetClassesForProjectResponse](../../models/getclassesforprojectresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_vectors_for_raster

Lists the vector layers for a raster. This won't return the vector features, just the names and identifiers of the vector layers.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-vectors-for-raster" method="get" path="/v2/vectors/for-raster/{raster_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.get_vectors_for_raster(raster_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `raster_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetVectorsForRasterResponse](../../models/getvectorsforrasterresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_vectors_by_ids

Returns the vector layers matching the given ids, in one call.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-vectors-by-ids" method="post" path="/v2/vectors/get-by-ids" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.get_vectors_by_ids(request=[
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

**[models.GetVectorsByIdsResponse](../../models/getvectorsbyidsresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## create_class_in_project

Creates a class in a project. Classes are shared among all vectors in a project.

### Example Usage

<!-- UsageSnippet language="python" operationID="create-class-in-project" method="post" path="/v2/vectors/{project_id}/class" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.create_class_in_project(project_id="<id>", name="<value>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `project_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `name`                                                              | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `color`                                                             | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.CreateClassInProjectResponse](../../models/createclassinprojectresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## delete_class_in_project

Deletes a class together with its annotations in every vector of the project. A class models use is refused with 409, listing the models, unless `force` is set; those models then fail in this project until a class with the same name is created again. This cannot be undone.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete-class-in-project" method="delete" path="/v2/vectors/{project_id}/class/{class_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.delete_class_in_project(project_id="<id>", class_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                 | Type                                                                                                                      | Required                                                                                                                  | Description                                                                                                               |
| ------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| `project_id`                                                                                                              | *str*                                                                                                                     | :heavy_check_mark:                                                                                                        | N/A                                                                                                                       |
| `class_id`                                                                                                                | *str*                                                                                                                     | :heavy_check_mark:                                                                                                        | N/A                                                                                                                       |
| `force`                                                                                                                   | *Optional[bool]*                                                                                                          | :heavy_minus_sign:                                                                                                        | Delete it even if models use it. Those models then fail in this project until a class with the same name is created again |
| `retries`                                                                                                                 | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                          | :heavy_minus_sign:                                                                                                        | Configuration to override the default retry behavior of the client.                                                       |

### Response

**[models.DeleteClassInProjectResponse](../../models/deleteclassinprojectresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## update_class_in_project

Renames a class and/or changes its color. A field left out is left as it is.

### Example Usage

<!-- UsageSnippet language="python" operationID="update-class-in-project" method="patch" path="/v2/vectors/{project_id}/class/{class_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.update_class_in_project(project_id="<id>", class_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `project_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `class_id`                                                          | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `color`                                                             | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `name`                                                              | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.UpdateClassInProjectResponse](../../models/updateclassinprojectresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## delete_vector

Deletes a vector and its annotations. This cannot be undone.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete-vector" method="delete" path="/v2/vectors/{vector_id}/" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.delete_vector(vector_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `vector_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.DeleteVectorResponse](../../models/deletevectorresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## delete_annotations_in_vector

Deletes annotations of a vector.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete-annotations-in-vector" method="delete" path="/v2/vectors/{vector_id}/annotations" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.delete_annotations_in_vector(vector_id="<id>", annotation_ids=[
        408193,
        283478,
        537254,
    ])

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `vector_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `annotation_ids`                                                    | List[*int*]                                                         | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.DeleteAnnotationsInVectorResponse](../../models/deleteannotationsinvectorresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## create_annotations_in_vector

Creates annotations in a vector from raw geometry payloads. Invalid geometry is rejected with a generic 400, not per-item validation errors.

### Example Usage

<!-- UsageSnippet language="python" operationID="create-annotations-in-vector" method="post" path="/v2/vectors/{vector_id}/annotations" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.create_annotations_in_vector(vector_id="<id>", class_id="<id>", payload=[
        {
            "confidence": 5329.66,
            "polygon": "<value>",
        },
    ])

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                     | Type                                                                          | Required                                                                      | Description                                                                   |
| ----------------------------------------------------------------------------- | ----------------------------------------------------------------------------- | ----------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| `vector_id`                                                                   | *str*                                                                         | :heavy_check_mark:                                                            | N/A                                                                           |
| `class_id`                                                                    | *str*                                                                         | :heavy_check_mark:                                                            | N/A                                                                           |
| `payload`                                                                     | List[[models.AnnotationPayloadInput](../../models/annotationpayloadinput.md)] | :heavy_check_mark:                                                            | N/A                                                                           |
| `retries`                                                                     | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)              | :heavy_minus_sign:                                                            | Configuration to override the default retry behavior of the client.           |

### Response

**[models.CreateAnnotationsInVectorResponse](../../models/createannotationsinvectorresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## update_annotations_class

Moves annotations of a vector to another class of the project.

### Example Usage

<!-- UsageSnippet language="python" operationID="update-annotations-class" method="patch" path="/v2/vectors/{vector_id}/annotations/class" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.update_annotations_class(vector_id="<id>", annotation_ids=None, class_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `vector_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `annotation_ids`                                                    | List[*int*]                                                         | :heavy_check_mark:                                                  | N/A                                                                 |
| `class_id`                                                          | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.UpdateAnnotationsClassResponse](../../models/updateannotationsclassresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## update_annotations_properties

Merges properties into annotations of a vector, each annotation's keys replacing its same keys.

### Example Usage

<!-- UsageSnippet language="python" operationID="update-annotations-properties" method="patch" path="/v2/vectors/{vector_id}/annotations/properties" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.update_annotations_properties(vector_id="<id>", annotations=None)

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                             | Type                                                                                  | Required                                                                              | Description                                                                           |
| ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| `vector_id`                                                                           | *str*                                                                                 | :heavy_check_mark:                                                                    | N/A                                                                                   |
| `annotations`                                                                         | List[[models.AnnotationPropertiesUpdate](../../models/annotationpropertiesupdate.md)] | :heavy_check_mark:                                                                    | N/A                                                                                   |
| `retries`                                                                             | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                      | :heavy_minus_sign:                                                                    | Configuration to override the default retry behavior of the client.                   |

### Response

**[models.UpdateAnnotationsPropertiesResponse](../../models/updateannotationspropertiesresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## undelete_annotations

Restores deleted annotations of a vector, returning them.

### Example Usage

<!-- UsageSnippet language="python" operationID="undelete-annotations" method="post" path="/v2/vectors/{vector_id}/annotations/undelete" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.undelete_annotations(vector_id="<id>", annotation_ids=None)

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `vector_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `annotation_ids`                                                    | List[*int*]                                                         | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.UndeleteAnnotationsResponse](../../models/undeleteannotationsresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## update_annotation_geometry

Replaces an annotation's polygon, keeping its id, class and properties. Its confidence is kept unless one is sent.

### Example Usage

<!-- UsageSnippet language="python" operationID="update-annotation-geometry" method="patch" path="/v2/vectors/{vector_id}/annotations/{annotation_id}/geometry" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.update_annotation_geometry(vector_id="<id>", annotation_id=682892, polygon="<value>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `vector_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `annotation_id`                                                     | *int*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `polygon`                                                           | *str*                                                               | :heavy_check_mark:                                                  | WKB of the polygon, base64-encoded, in EPSG:3857                    |
| `confidence`                                                        | *Optional[float]*                                                   | :heavy_minus_sign:                                                  | Omit to keep the annotation's                                       |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.UpdateAnnotationGeometryResponse](../../models/updateannotationgeometryresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## copy_vector

Copies a vector and its annotations onto another raster, in the same or another project, returning the copy. Classes are matched by name in the destination project.

### Example Usage

<!-- UsageSnippet language="python" operationID="copy-vector" method="post" path="/v2/vectors/{vector_id}/copy" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.copy_vector(vector_id="<id>", raster_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `vector_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `raster_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | The raster to put the vector on, in any project                     |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.CopyVectorResponse](../../models/copyvectorresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_vector_features

Returns the vector features (annotations) of a vector.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-vector-features" method="get" path="/v2/vectors/{vector_id}/features" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.get_vector_features(vector_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `vector_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetVectorFeaturesResponse](../../models/getvectorfeaturesresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## merge_vectors

Moves every annotation of the source vectors into this vector, keeping their ids, and deletes the source vectors. The sources must be in the vector's project. This cannot be undone.

### Example Usage

<!-- UsageSnippet language="python" operationID="merge-vectors" method="post" path="/v2/vectors/{vector_id}/merge" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.merge_vectors(vector_id="<id>", source_vector_ids=[
        "<value 1>",
        "<value 2>",
        "<value 3>",
    ])

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                          | Type                                                                               | Required                                                                           | Description                                                                        |
| ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| `vector_id`                                                                        | *str*                                                                              | :heavy_check_mark:                                                                 | N/A                                                                                |
| `source_vector_ids`                                                                | List[*str*]                                                                        | :heavy_check_mark:                                                                 | Vectors of the same project whose annotations move into this one. They are deleted |
| `retries`                                                                          | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                   | :heavy_minus_sign:                                                                 | Configuration to override the default retry behavior of the client.                |

### Response

**[models.MergeVectorsResponse](../../models/mergevectorsresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## move_vector

Moves a vector and its annotations onto another raster, in the same or another project. Classes are matched by name in the destination project. Needs the right to edit the vector and to create vectors where it goes.

### Example Usage

<!-- UsageSnippet language="python" operationID="move-vector" method="patch" path="/v2/vectors/{vector_id}/move" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.move_vector(vector_id="<id>", raster_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `vector_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `raster_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | The raster to put the vector on, in any project                     |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.MoveVectorResponse](../../models/movevectorresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## rename_vector

Renames a vector layer.

### Example Usage

<!-- UsageSnippet language="python" operationID="rename-vector" method="patch" path="/v2/vectors/{vector_id}/rename" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.rename_vector(vector_id="<id>", name="<value>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `vector_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `name`                                                              | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.RenameVectorResponse](../../models/renamevectorresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## upload_geojson

Creates annotations by uploading a GeoJSON file. Only Polygon features in EPSG:3857 are accepted; per-feature failures are collected into the response's `errored` list instead of failing the whole upload.

### Example Usage

<!-- UsageSnippet language="python" operationID="upload-geojson" method="post" path="/v2/vectors/{vector_id}/upload-geojson/" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.upload_geojson(vector_id="<id>", file={
        "file_name": "example.file",
        "content": open("example.file", "rb"),
    })

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `vector_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `file`                                                              | [models.UploadGeojsonFile](../../models/uploadgeojsonfile.md)       | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.UploadGeojsonResponse](../../models/uploadgeojsonresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## upload_geopkg

Creates annotations by uploading a GeoPackage file. Same partial-failure behavior as the GeoJSON upload.

### Example Usage

<!-- UsageSnippet language="python" operationID="upload_geopkg" method="post" path="/v2/vectors/{vector_id}/upload-gpkg/" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.upload_geopkg(vector_id="<id>", file={
        "file_name": "example.file",
        "content": open("example.file", "rb"),
    })

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `vector_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `file`                                                              | [models.UploadGeopkgFile](../../models/uploadgeopkgfile.md)         | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.UploadGeopkgResponse](../../models/uploadgeopkgresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## upload_shapefile

Creates annotations by uploading a zipped Shapefile. Same partial-failure behavior as the GeoJSON upload.

### Example Usage

<!-- UsageSnippet language="python" operationID="upload_shapefile" method="post" path="/v2/vectors/{vector_id}/upload-shp/" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.vectors.upload_shapefile(vector_id="<id>", file={
        "file_name": "example.file",
        "content": open("example.file", "rb"),
    })

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `vector_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `file`                                                              | [models.UploadShapefileFile](../../models/uploadshapefilefile.md)   | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.UploadShapefileResponse](../../models/uploadshapefileresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |
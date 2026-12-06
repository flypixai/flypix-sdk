# Workspaces

## Overview

### Available Operations

* [create_workspace](#create_workspace) - Create workspace
* [get_workspaces_for_project](#get_workspaces_for_project) - List workspaces for project
* [delete_workspace](#delete_workspace) - Delete workspace
* [get_workspace](#get_workspace) - Get workspace
* [update_workspace](#update_workspace) - Update workspace
* [get_scenes_in_workspace](#get_scenes_in_workspace) - List workspace scenes
* [create_scenes_in_workspace](#create_scenes_in_workspace) - Create scenes
* [reorder_scenes](#reorder_scenes) - Reorder scenes
* [remove_scene_from_workspace](#remove_scene_from_workspace) - Remove scene
* [save_scene](#save_scene) - Save scene

## create_workspace

Creates an empty workspace in a project folder: a saved view made of an ordered list of scenes, each showing rasters. Add scenes with create-scenes-in-workspace.

### Example Usage

<!-- UsageSnippet language="python" operationID="create-workspace" method="post" path="/v2/workspaces/" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.workspaces.create_workspace(name="<value>", project_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `name`                                                              | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `project_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `description`                                                       | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `folder_id`                                                         | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | Omit for the project's root                                         |
| `tags`                                                              | List[*str*]                                                         | :heavy_minus_sign:                                                  | N/A                                                                 |
| `thumbnail_file_id`                                                 | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.CreateWorkspaceResponse](../../models/createworkspaceresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_workspaces_for_project

Lists the workspaces directly in one folder of a project, its root by default.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-workspaces-for-project" method="get" path="/v2/workspaces/for-project/{project_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.workspaces.get_workspaces_for_project(project_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `project_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `folder_id`                                                         | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | List the workspaces in this folder. Omit for the project's root     |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetWorkspacesForProjectResponse](../../models/getworkspacesforprojectresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## delete_workspace

Deletes a workspace. The rasters it shows stay. This cannot be undone.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete-workspace" method="delete" path="/v2/workspaces/{workspace_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.workspaces.delete_workspace(workspace_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `workspace_id`                                                      | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.DeleteWorkspaceResponse](../../models/deleteworkspaceresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_workspace

Returns one workspace, with its scene ids in order.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-workspace" method="get" path="/v2/workspaces/{workspace_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.workspaces.get_workspace(workspace_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `workspace_id`                                                      | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetWorkspaceResponse](../../models/getworkspaceresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## update_workspace

Renames a workspace and/or replaces its description, tags or thumbnail. A field left out is left as it is; a description, tags or thumbnail cannot be cleared once set.

### Example Usage

<!-- UsageSnippet language="python" operationID="update-workspace" method="patch" path="/v2/workspaces/{workspace_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.workspaces.update_workspace(workspace_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `workspace_id`                                                      | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `description`                                                       | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `name`                                                              | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `tags`                                                              | List[*str*]                                                         | :heavy_minus_sign:                                                  | Replaces the workspace's tags                                       |
| `thumbnail_file_id`                                                 | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.UpdateWorkspaceResponse](../../models/updateworkspaceresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_scenes_in_workspace

Lists a workspace's scenes, in order, with the rasters each shows.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-scenes-in-workspace" method="get" path="/v2/workspaces/{workspace_id}/scenes" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.workspaces.get_scenes_in_workspace(workspace_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `workspace_id`                                                      | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetScenesInWorkspaceResponse](../../models/getscenesinworkspaceresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## create_scenes_in_workspace

Appends scenes to a workspace, in order. Either all of them are created or none is.

### Example Usage

<!-- UsageSnippet language="python" operationID="create-scenes-in-workspace" method="post" path="/v2/workspaces/{workspace_id}/scenes" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.workspaces.create_scenes_in_workspace(workspace_id="<id>", scenes=[
        {
            "rasters": [],
        },
    ])

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `workspace_id`                                                      | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `scenes`                                                            | List[[models.SceneBody](../../models/scenebody.md)]                 | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.CreateScenesInWorkspaceResponse](../../models/createscenesinworkspaceresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## reorder_scenes

Puts a workspace's scenes in a new order. `scene_ids` must list every scene of the workspace exactly once.

### Example Usage

<!-- UsageSnippet language="python" operationID="reorder-scenes" method="put" path="/v2/workspaces/{workspace_id}/scenes/order" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.workspaces.reorder_scenes(workspace_id="<id>", scene_ids=[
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
| `workspace_id`                                                      | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `scene_ids`                                                         | List[*str*]                                                         | :heavy_check_mark:                                                  | Every scene of the workspace, in the new order                      |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ReorderScenesResponse](../../models/reorderscenesresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## remove_scene_from_workspace

Deletes a scene of a workspace. This cannot be undone.

### Example Usage

<!-- UsageSnippet language="python" operationID="remove-scene-from-workspace" method="delete" path="/v2/workspaces/{workspace_id}/scenes/{scene_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.workspaces.remove_scene_from_workspace(workspace_id="<id>", scene_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `workspace_id`                                                      | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `scene_id`                                                          | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.RemoveSceneFromWorkspaceResponse](../../models/removescenefromworkspaceresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## save_scene

Saves a scene of a workspace, replacing its name, rasters and their display settings, and lock.

### Example Usage

<!-- UsageSnippet language="python" operationID="save-scene" method="put" path="/v2/workspaces/{workspace_id}/scenes/{scene_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.workspaces.save_scene(workspace_id="<id>", scene_id="<id>", rasters=[
        {
            "raster_id": "<id>",
        },
    ])

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `workspace_id`                                                      | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `scene_id`                                                          | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `rasters`                                                           | List[[models.SceneRasterInput](../../models/scenerasterinput.md)]   | :heavy_check_mark:                                                  | The rasters the scene shows, bottom first                           |
| `is_locked`                                                         | *Optional[bool]*                                                    | :heavy_minus_sign:                                                  | Keeps the scene from being edited in the app                        |
| `name`                                                              | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.SaveSceneResponse](../../models/savesceneresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |
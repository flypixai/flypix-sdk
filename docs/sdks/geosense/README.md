# Geosense

## Overview

### Available Operations

* [create_session_in_project](#create_session_in_project) - Start geosense session
* [get_sessions_for_project](#get_sessions_for_project) - List geosense sessions for project
* [delete_session](#delete_session) - Delete geosense session
* [get_session](#get_session) - Get geosense session
* [create_session_artifact](#create_session_artifact) - Create session artifact
* [get_session_artifact](#get_session_artifact) - Get session artifact
* [send_message](#send_message) - Send geosense message
* [resume_message](#resume_message) - Resume paused geosense turn
* [rename_session](#rename_session) - Rename geosense session

## create_session_in_project

Starts a new geosense chat session for a project.

### Example Usage

<!-- UsageSnippet language="python" operationID="create-session-in-project" method="post" path="/v2/geosense/session/{project_id}/" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.geosense.create_session_in_project(project_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `project_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.CreateSessionInProjectResponse](../../models/createsessioninprojectresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_sessions_for_project

Lists a project's geosense sessions, without their messages.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-sessions-for-project" method="get" path="/v2/geosense/sessions/for-project/{project_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.geosense.get_sessions_for_project(project_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `project_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetSessionsForProjectResponse](../../models/getsessionsforprojectresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## delete_session

Deletes a geosense session and its messages. This cannot be undone.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete-session" method="delete" path="/v2/geosense/{session_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.geosense.delete_session(session_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `session_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.DeleteSessionResponse](../../models/deletesessionresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_session

Returns a geosense session with its messages, and the tool call its last turn is paused on, if any.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-session" method="get" path="/v2/geosense/{session_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.geosense.get_session(session_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `session_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetSessionResponse](../../models/getsessionresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## create_session_artifact

Creates an artifact in a geosense session.

### Example Usage

<!-- UsageSnippet language="python" operationID="create-session-artifact" method="post" path="/v2/geosense/{session_id}/artifact/" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.geosense.create_session_artifact(session_id="<id>", artifact_data={
        "key": "<value>",
    }, type_="data")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                       | Type                                                                                            | Required                                                                                        | Description                                                                                     |
| ----------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| `session_id`                                                                                    | *str*                                                                                           | :heavy_check_mark:                                                                              | N/A                                                                                             |
| `artifact_data`                                                                                 | Dict[str, *Any*]                                                                                | :heavy_check_mark:                                                                              | N/A                                                                                             |
| `type_`                                                                                         | [models.CreateSessionArtifactInputBodyType](../../models/createsessionartifactinputbodytype.md) | :heavy_check_mark:                                                                              | N/A                                                                                             |
| `retries`                                                                                       | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                | :heavy_minus_sign:                                                                              | Configuration to override the default retry behavior of the client.                             |

### Response

**[models.CreateSessionArtifactResponse](../../models/createsessionartifactresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_session_artifact

Returns an artifact from a geosense session.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-session-artifact" method="get" path="/v2/geosense/{session_id}/artifact/{artifact_id}" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.geosense.get_session_artifact(session_id="<id>", artifact_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `session_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `artifact_id`                                                       | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetSessionArtifactResponse](../../models/getsessionartifactresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## send_message

Sends a chat message in a geosense session, optionally grounded in prior artifacts via `context` and in vectors or rasters. When the reply has a `pending_approval`, the turn is paused on a destructive or credit-spending tool call until it is resumed.

### Example Usage

<!-- UsageSnippet language="python" operationID="send-message" method="post" path="/v2/geosense/{session_id}/message/" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.geosense.send_message(session_id="<id>", user_message="<value>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                               | Type                                                                    | Required                                                                | Description                                                             |
| ----------------------------------------------------------------------- | ----------------------------------------------------------------------- | ----------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| `session_id`                                                            | *str*                                                                   | :heavy_check_mark:                                                      | N/A                                                                     |
| `user_message`                                                          | *str*                                                                   | :heavy_check_mark:                                                      | N/A                                                                     |
| `context`                                                               | List[[models.MessageContextInput](../../models/messagecontextinput.md)] | :heavy_minus_sign:                                                      | N/A                                                                     |
| `raster_ids`                                                            | List[*str*]                                                             | :heavy_minus_sign:                                                      | Rasters the message is about                                            |
| `vector_ids`                                                            | List[*str*]                                                             | :heavy_minus_sign:                                                      | Vector layers the message is about                                      |
| `retries`                                                               | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)        | :heavy_minus_sign:                                                      | Configuration to override the default retry behavior of the client.     |

### Response

**[models.SendMessageResponse](../../models/sendmessageresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## resume_message

Approves or rejects the tool call a turn is paused on (the message's `pending_approval`), then continues the turn and returns its reply.

### Example Usage

<!-- UsageSnippet language="python" operationID="resume-message" method="post" path="/v2/geosense/{session_id}/message/resume" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.geosense.resume_message(session_id="<id>", approved=False)

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `session_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `approved`                                                          | *bool*                                                              | :heavy_check_mark:                                                  | Run the paused tool call, or skip it                                |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ResumeMessageResponse](../../models/resumemessageresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## rename_session

Changes a geosense session's title.

### Example Usage

<!-- UsageSnippet language="python" operationID="rename-session" method="patch" path="/v2/geosense/{session_id}/rename" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.geosense.rename_session(session_id="<id>", title="<value>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `session_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `title`                                                             | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.RenameSessionResponse](../../models/renamesessionresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |
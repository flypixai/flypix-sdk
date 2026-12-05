# Members

## Overview

### Available Operations

* [get_invites_for_tenant](#get_invites_for_tenant) - List invites
* [create_invite](#create_invite) - Invite to tenant
* [revoke_invite](#revoke_invite) - Revoke invite
* [get_tenant_members](#get_tenant_members) - List tenant members
* [set_member_role](#set_member_role) - Set member role

## get_invites_for_tenant

Lists the tenant's invites, whatever their status.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-invites-for-tenant" method="get" path="/v2/users/invites" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.members.get_invites_for_tenant(offset=0, limit=200)

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `offset`                                                            | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `limit`                                                             | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetInvitesForTenantResponse](../../models/getinvitesfortenantresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## create_invite

Invites someone to the tenant by email, with the tenant role they get on accepting. The invitation email is sent for you; it expires after 7 days. Only the tenant's owner may.

### Example Usage

<!-- UsageSnippet language="python" operationID="create-invite" method="post" path="/v2/users/invites" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.members.create_invite(email="Joe_Borer@gmail.com", role="GUEST")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                               | Type                                                                                    | Required                                                                                | Description                                                                             |
| --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| `email`                                                                                 | *str*                                                                                   | :heavy_check_mark:                                                                      | N/A                                                                                     |
| `role`                                                                                  | [Optional[models.CreateInviteInputBodyRole]](../../models/createinviteinputbodyrole.md) | :heavy_minus_sign:                                                                      | The tenant role the invitee gets. OPERATOR is the annotator role                        |
| `retries`                                                                               | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                        | :heavy_minus_sign:                                                                      | Configuration to override the default retry behavior of the client.                     |

### Response

**[models.CreateInviteResponse](../../models/createinviteresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## revoke_invite

Revokes an invite that was not accepted yet. Only the tenant's owner may.

### Example Usage

<!-- UsageSnippet language="python" operationID="revoke-invite" method="post" path="/v2/users/invites/{invite_id}/revoke" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.members.revoke_invite(invite_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `invite_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.RevokeInviteResponse](../../models/revokeinviteresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## get_tenant_members

Lists the tenant's members and the roles each holds on the whole tenant.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-tenant-members" method="get" path="/v2/users/members" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.members.get_tenant_members()

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetTenantMembersResponse](../../models/gettenantmembersresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |

## set_member_role

Replaces a member's tenant role with MEMBER, OPERATOR (annotator), VIEWER or GUEST. Only the tenant's owner may; an owner's own role is not changed through the API (409).

### Example Usage

<!-- UsageSnippet language="python" operationID="set-member-role" method="put" path="/v2/users/members/{user_id}/role" -->
```python
from flypix import Flypix, models


with Flypix(
    security=models.Security(
        api_key="<YOUR_API_KEY_HERE>",
    ),
) as f_client:

    res = f_client.members.set_member_role(user_id="<id>", role="VIEWER")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                       | Type                                                                            | Required                                                                        | Description                                                                     |
| ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| `user_id`                                                                       | *str*                                                                           | :heavy_check_mark:                                                              | N/A                                                                             |
| `role`                                                                          | [models.SetMemberRoleInputBodyRole](../../models/setmemberroleinputbodyrole.md) | :heavy_check_mark:                                                              | OPERATOR is the annotator role                                                  |
| `retries`                                                                       | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                | :heavy_minus_sign:                                                              | Configuration to override the default retry behavior of the client.             |

### Response

**[models.SetMemberRoleResponse](../../models/setmemberroleresponse.md)**

### Errors

| Error Type                | Status Code               | Content Type              |
| ------------------------- | ------------------------- | ------------------------- |
| errors.FlyPixDefaultError | 4XX, 5XX                  | \*/\*                     |
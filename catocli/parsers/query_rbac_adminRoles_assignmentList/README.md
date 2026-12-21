
## CATO-CLI - query.rbac.adminRoles.assignmentList:
[Click here](https://api.catonetworks.com/documentation/#query-query.rbac.adminRoles.assignmentList) for documentation on this operation.

### Usage for query.rbac.adminRoles.assignmentList:

```bash
catocli query rbac adminRoles assignmentList -h

catocli query rbac adminRoles assignmentList <json>

catocli query rbac adminRoles assignmentList --json-file query.rbac.adminRoles.assignmentList.json

catocli query rbac adminRoles assignmentList '{"rbacAdminRolesAssignmentListInput":{"filter":{"adminId":{"eq":"id","in":["id1","id2"],"neq":"id","nin":["id1","id2"]},"adminName":{"eq":"string","in":["string1","string2"],"neq":"string","nin":["string1","string2"]},"id":{"eq":"id","in":["id1","id2"],"neq":"id","nin":["id1","id2"]},"role":{"eq":"id","in":["id1","id2"],"neq":"id","nin":["id1","id2"]},"source":{"eq":"MANUAL","in":["MANUAL"],"neq":"MANUAL","nin":["MANUAL"]}},"paging":{"from":1,"limit":1},"sort":{"adminName":{"direction":"ASC","priority":1}}}}'

catocli query rbac adminRoles assignmentList '{
    "rbacAdminRolesAssignmentListInput": {
        "filter": {
            "adminId": {
                "eq": "id",
                "in": [
                    "id1",
                    "id2"
                ],
                "neq": "id",
                "nin": [
                    "id1",
                    "id2"
                ]
            },
            "adminName": {
                "eq": "string",
                "in": [
                    "string1",
                    "string2"
                ],
                "neq": "string",
                "nin": [
                    "string1",
                    "string2"
                ]
            },
            "id": {
                "eq": "id",
                "in": [
                    "id1",
                    "id2"
                ],
                "neq": "id",
                "nin": [
                    "id1",
                    "id2"
                ]
            },
            "role": {
                "eq": "id",
                "in": [
                    "id1",
                    "id2"
                ],
                "neq": "id",
                "nin": [
                    "id1",
                    "id2"
                ]
            },
            "source": {
                "eq": "MANUAL",
                "in": [
                    "MANUAL"
                ],
                "neq": "MANUAL",
                "nin": [
                    "MANUAL"
                ]
            }
        },
        "paging": {
            "from": 1,
            "limit": 1
        },
        "sort": {
            "adminName": {
                "direction": "ASC",
                "priority": 1
            }
        }
    }
}'
```

#### Operation Arguments for query.rbac.adminRoles.assignmentList ####

`accountId` [ID] - (required) ID of the account whose roles, permissions, and role assignments are queried.
`rbacAdminRolesAssignmentListInput` [RbacAdminRolesAssignmentListInput] - (required) Filter, sort, and paging criteria. Omit to list the first 100 admins sorted by name; a page holds at most 1000.

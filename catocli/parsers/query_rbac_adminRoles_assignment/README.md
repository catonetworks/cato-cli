
## CATO-CLI - query.rbac.adminRoles.assignment:
[Click here](https://api.catonetworks.com/documentation/#query-query.rbac.adminRoles.assignment) for documentation on this operation.

### Usage for query.rbac.adminRoles.assignment:

```bash
catocli query rbac adminRoles assignment -h

catocli query rbac adminRoles assignment <json>

catocli query rbac adminRoles assignment --json-file query.rbac.adminRoles.assignment.json

catocli query rbac adminRoles assignment '{"adminId":"id"}'

catocli query rbac adminRoles assignment '{
    "adminId": "id"
}'
```

#### Operation Arguments for query.rbac.adminRoles.assignment ####

`accountId` [ID] - (required) ID of the account whose roles, permissions, and role assignments are queried.
`adminId` [ID] - (required) Unique identifier of the admin.

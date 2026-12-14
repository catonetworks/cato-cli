
## CATO-CLI - mutation.rbac.roleManagement.deleteRole:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.rbac.roleManagement.deleteRole) for documentation on this operation.

### Usage for mutation.rbac.roleManagement.deleteRole:

```bash
catocli mutation rbac roleManagement deleteRole -h

catocli mutation rbac roleManagement deleteRole <json>

catocli mutation rbac roleManagement deleteRole --json-file mutation.rbac.roleManagement.deleteRole.json

catocli mutation rbac roleManagement deleteRole '{"roleManagementDeleteRoleInput":{"id":"id"}}'

catocli mutation rbac roleManagement deleteRole '{
    "roleManagementDeleteRoleInput": {
        "id": "id"
    }
}'
```

#### Operation Arguments for mutation.rbac.roleManagement.deleteRole ####

`accountId` [ID] - (required) ID of the account whose custom roles and role assignments are modified.
`roleManagementDeleteRoleInput` [RoleManagementDeleteRoleInput] - (required) The custom role to delete.


## CATO-CLI - mutation.rbac.adminRoles.updateAssignment:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.rbac.adminRoles.updateAssignment) for documentation on this operation.

### Usage for mutation.rbac.adminRoles.updateAssignment:

```bash
catocli mutation rbac adminRoles updateAssignment -h

catocli mutation rbac adminRoles updateAssignment <json>

catocli mutation rbac adminRoles updateAssignment --json-file mutation.rbac.adminRoles.updateAssignment.json

catocli mutation rbac adminRoles updateAssignment '{"rbacAdminRolesUpdateAssignmentInput":{"admin":{"by":"ID","input":"string"},"allowAllSites":"NONE","allowAllUsers":"NONE","allowViewingUnobfuscatedData":true,"allowedEntity":{"add":[{"action":"NONE","ref":{"by":"ID","input":"string"},"type":"SITE"}],"remove":[{"ref":{"by":"ID","input":"string"},"type":"SITE"}],"set":[{"action":"NONE","ref":{"by":"ID","input":"string"},"type":"SITE"}],"update":[{"action":"NONE","ref":{"by":"ID","input":"string"},"type":"SITE"}]},"managedRole":{"add":[{"allowedAccount":[{"by":"ID","input":"string"}],"role":{"by":"ID","input":"string"}}],"remove":[{"by":"ID","input":"string"}],"set":[{"allowedAccount":[{"by":"ID","input":"string"}],"role":{"by":"ID","input":"string"}}],"update":[{"allowedAccount":[{"by":"ID","input":"string"}],"role":{"by":"ID","input":"string"}}]},"role":[{"by":"ID","input":"string"}]}}'

catocli mutation rbac adminRoles updateAssignment '{
    "rbacAdminRolesUpdateAssignmentInput": {
        "admin": {
            "by": "ID",
            "input": "string"
        },
        "allowAllSites": "NONE",
        "allowAllUsers": "NONE",
        "allowViewingUnobfuscatedData": true,
        "allowedEntity": {
            "add": [
                {
                    "action": "NONE",
                    "ref": {
                        "by": "ID",
                        "input": "string"
                    },
                    "type": "SITE"
                }
            ],
            "remove": [
                {
                    "ref": {
                        "by": "ID",
                        "input": "string"
                    },
                    "type": "SITE"
                }
            ],
            "set": [
                {
                    "action": "NONE",
                    "ref": {
                        "by": "ID",
                        "input": "string"
                    },
                    "type": "SITE"
                }
            ],
            "update": [
                {
                    "action": "NONE",
                    "ref": {
                        "by": "ID",
                        "input": "string"
                    },
                    "type": "SITE"
                }
            ]
        },
        "managedRole": {
            "add": [
                {
                    "allowedAccount": [
                        {
                            "by": "ID",
                            "input": "string"
                        }
                    ],
                    "role": {
                        "by": "ID",
                        "input": "string"
                    }
                }
            ],
            "remove": [
                {
                    "by": "ID",
                    "input": "string"
                }
            ],
            "set": [
                {
                    "allowedAccount": [
                        {
                            "by": "ID",
                            "input": "string"
                        }
                    ],
                    "role": {
                        "by": "ID",
                        "input": "string"
                    }
                }
            ],
            "update": [
                {
                    "allowedAccount": [
                        {
                            "by": "ID",
                            "input": "string"
                        }
                    ],
                    "role": {
                        "by": "ID",
                        "input": "string"
                    }
                }
            ]
        },
        "role": [
            {
                "by": "ID",
                "input": "string"
            }
        ]
    }
}'
```

#### Operation Arguments for mutation.rbac.adminRoles.updateAssignment ####

`accountId` [ID] - (required) ID of the account whose custom roles and role assignments are modified.
`rbacAdminRolesUpdateAssignmentInput` [RbacAdminRolesUpdateAssignmentInput] - (required) The admin whose assignment changes, its replacement roles, and the edits to its managed roles and allowed entities.

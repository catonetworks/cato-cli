
## CATO-CLI - mutation.licensing.disableServiceForManagedAccount:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.licensing.disableServiceForManagedAccount) for documentation on this operation.

### Usage for mutation.licensing.disableServiceForManagedAccount:

```bash
catocli mutation licensing disableServiceForManagedAccount -h

catocli mutation licensing disableServiceForManagedAccount <json>

catocli mutation licensing disableServiceForManagedAccount --json-file mutation.licensing.disableServiceForManagedAccount.json

catocli mutation licensing disableServiceForManagedAccount '{"disableServiceForManagedAccountInput":{"managedAccountId":"id","service":"CATO_SITE"}}'

catocli mutation licensing disableServiceForManagedAccount '{
    "disableServiceForManagedAccountInput": {
        "managedAccountId": "id",
        "service": "CATO_SITE"
    }
}'
```

#### Operation Arguments for mutation.licensing.disableServiceForManagedAccount ####

`accountId` [ID] - (required) Identifier of the account in which to perform the operation.
`disableServiceForManagedAccountInput` [DisableServiceForManagedAccountInput] - (required) Input for the disable-service-for-managed-account operation.

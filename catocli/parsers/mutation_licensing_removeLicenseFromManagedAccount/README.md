
## CATO-CLI - mutation.licensing.removeLicenseFromManagedAccount:
[Click here](https://api.catonetworks.com/documentation/#mutation-mutation.licensing.removeLicenseFromManagedAccount) for documentation on this operation.

### Usage for mutation.licensing.removeLicenseFromManagedAccount:

```bash
catocli mutation licensing removeLicenseFromManagedAccount -h

catocli mutation licensing removeLicenseFromManagedAccount <json>

catocli mutation licensing removeLicenseFromManagedAccount --json-file mutation.licensing.removeLicenseFromManagedAccount.json

catocli mutation licensing removeLicenseFromManagedAccount '{"removeLicenseFromManagedAccountInput":{"licenseId":"id","managedAccountId":"id"}}'

catocli mutation licensing removeLicenseFromManagedAccount '{
    "removeLicenseFromManagedAccountInput": {
        "licenseId": "id",
        "managedAccountId": "id"
    }
}'
```

#### Operation Arguments for mutation.licensing.removeLicenseFromManagedAccount ####

`accountId` [ID] - (required) Identifier of the account in which to perform the operation.
`removeLicenseFromManagedAccountInput` [RemoveLicenseFromManagedAccountInput] - (required) Input for the remove-license-from-managed-account operation.

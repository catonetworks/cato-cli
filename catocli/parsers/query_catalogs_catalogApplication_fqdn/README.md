
## CATO-CLI - query.catalogs.catalogApplication.fqdn:
[Click here](https://api.catonetworks.com/documentation/#query-query.catalogs.catalogApplication.fqdn) for documentation on this operation.

### Usage for query.catalogs.catalogApplication.fqdn:

```bash
catocli query catalogs catalogApplication fqdn -h

catocli query catalogs catalogApplication fqdn <json>

catocli query catalogs catalogApplication fqdn --json-file query.catalogs.catalogApplication.fqdn.json

catocli query catalogs catalogApplication fqdn '{"applicationRefInput":{"by":"ID","input":"string"}}'

catocli query catalogs catalogApplication fqdn '{
    "applicationRefInput": {
        "by": "ID",
        "input": "string"
    }
}'
```

#### Operation Arguments for query.catalogs.catalogApplication.fqdn ####

`accountId` [ID] - (required) N/A
`applicationRefInput` [ApplicationRefInput] - (required) Reference to the catalog application, by ID or by name.

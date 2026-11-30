
from ..customParserApiClient import createRequest, get_help
from ...Utils.help_formatter import CustomSubparserHelpFormatter

def mutation_externalAccess_parse(mutation_subparsers):
    mutation_externalAccess_parser = mutation_subparsers.add_parser('externalAccess', 
            help='externalAccess() mutation operation', 
            usage=get_help("mutation_externalAccess"), formatter_class=CustomSubparserHelpFormatter)

    def _show_mutation_externalAccess_help(args, configuration=None):
        """Show help when mutation_externalAccess is called without subcommand"""
        print("\ncatocli mutation externalAccess <subcommand> [options]")
        print("\nAvailable subcommands:")
        print("  resolveIncomingAccessRequest   resolveIncomingAccessRequest operation\n  addPartnerAccessRequest        addPartnerAccessRequest operation\n  updatePartnerAccessRequest     updatePartnerAccessRequest operation\n  revokePartnerAccess            revokePartnerAccess operation\n  cancelPartnerAccess            cancelPartnerAccess operation")
        print("\nFor help on a specific subcommand:")
        print("  catocli mutation externalAccess <subcommand> -h")
        return None

    mutation_externalAccess_subparsers = mutation_externalAccess_parser.add_subparsers()
    mutation_externalAccess_parser.set_defaults(func=_show_mutation_externalAccess_help)

    mutation_externalAccess_resolveIncomingAccessRequest_parser = mutation_externalAccess_subparsers.add_parser('resolveIncomingAccessRequest', 
            help='resolveIncomingAccessRequest() externalAccess operation', 
            usage=get_help("mutation_externalAccess_resolveIncomingAccessRequest"))

    mutation_externalAccess_resolveIncomingAccessRequest_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_externalAccess_resolveIncomingAccessRequest_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_externalAccess_resolveIncomingAccessRequest_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_externalAccess_resolveIncomingAccessRequest_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_externalAccess_resolveIncomingAccessRequest_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_externalAccess_resolveIncomingAccessRequest_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_externalAccess_resolveIncomingAccessRequest_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_externalAccess_resolveIncomingAccessRequest_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_externalAccess_resolveIncomingAccessRequest_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_externalAccess_resolveIncomingAccessRequest_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_externalAccess_resolveIncomingAccessRequest_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_externalAccess_resolveIncomingAccessRequest_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_externalAccess_resolveIncomingAccessRequest_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_externalAccess_resolveIncomingAccessRequest_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_externalAccess_resolveIncomingAccessRequest_parser.set_defaults(func=createRequest,operation_name='mutation.externalAccess.resolveIncomingAccessRequest')

    mutation_externalAccess_addPartnerAccessRequest_parser = mutation_externalAccess_subparsers.add_parser('addPartnerAccessRequest', 
            help='addPartnerAccessRequest() externalAccess operation', 
            usage=get_help("mutation_externalAccess_addPartnerAccessRequest"))

    mutation_externalAccess_addPartnerAccessRequest_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_externalAccess_addPartnerAccessRequest_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_externalAccess_addPartnerAccessRequest_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_externalAccess_addPartnerAccessRequest_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_externalAccess_addPartnerAccessRequest_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_externalAccess_addPartnerAccessRequest_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_externalAccess_addPartnerAccessRequest_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_externalAccess_addPartnerAccessRequest_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_externalAccess_addPartnerAccessRequest_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_externalAccess_addPartnerAccessRequest_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_externalAccess_addPartnerAccessRequest_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_externalAccess_addPartnerAccessRequest_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_externalAccess_addPartnerAccessRequest_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_externalAccess_addPartnerAccessRequest_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_externalAccess_addPartnerAccessRequest_parser.set_defaults(func=createRequest,operation_name='mutation.externalAccess.addPartnerAccessRequest')

    mutation_externalAccess_updatePartnerAccessRequest_parser = mutation_externalAccess_subparsers.add_parser('updatePartnerAccessRequest', 
            help='updatePartnerAccessRequest() externalAccess operation', 
            usage=get_help("mutation_externalAccess_updatePartnerAccessRequest"))

    mutation_externalAccess_updatePartnerAccessRequest_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_externalAccess_updatePartnerAccessRequest_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_externalAccess_updatePartnerAccessRequest_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_externalAccess_updatePartnerAccessRequest_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_externalAccess_updatePartnerAccessRequest_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_externalAccess_updatePartnerAccessRequest_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_externalAccess_updatePartnerAccessRequest_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_externalAccess_updatePartnerAccessRequest_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_externalAccess_updatePartnerAccessRequest_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_externalAccess_updatePartnerAccessRequest_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_externalAccess_updatePartnerAccessRequest_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_externalAccess_updatePartnerAccessRequest_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_externalAccess_updatePartnerAccessRequest_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_externalAccess_updatePartnerAccessRequest_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_externalAccess_updatePartnerAccessRequest_parser.set_defaults(func=createRequest,operation_name='mutation.externalAccess.updatePartnerAccessRequest')

    mutation_externalAccess_revokePartnerAccess_parser = mutation_externalAccess_subparsers.add_parser('revokePartnerAccess', 
            help='revokePartnerAccess() externalAccess operation', 
            usage=get_help("mutation_externalAccess_revokePartnerAccess"))

    mutation_externalAccess_revokePartnerAccess_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_externalAccess_revokePartnerAccess_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_externalAccess_revokePartnerAccess_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_externalAccess_revokePartnerAccess_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_externalAccess_revokePartnerAccess_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_externalAccess_revokePartnerAccess_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_externalAccess_revokePartnerAccess_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_externalAccess_revokePartnerAccess_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_externalAccess_revokePartnerAccess_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_externalAccess_revokePartnerAccess_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_externalAccess_revokePartnerAccess_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_externalAccess_revokePartnerAccess_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_externalAccess_revokePartnerAccess_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_externalAccess_revokePartnerAccess_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_externalAccess_revokePartnerAccess_parser.set_defaults(func=createRequest,operation_name='mutation.externalAccess.revokePartnerAccess')

    mutation_externalAccess_cancelPartnerAccess_parser = mutation_externalAccess_subparsers.add_parser('cancelPartnerAccess', 
            help='cancelPartnerAccess() externalAccess operation', 
            usage=get_help("mutation_externalAccess_cancelPartnerAccess"))

    mutation_externalAccess_cancelPartnerAccess_parser.add_argument('json', nargs='?', default='{}', help='Variables in JSON format (defaults to empty object if not provided).')
    mutation_externalAccess_cancelPartnerAccess_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    mutation_externalAccess_cancelPartnerAccess_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    mutation_externalAccess_cancelPartnerAccess_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    mutation_externalAccess_cancelPartnerAccess_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    mutation_externalAccess_cancelPartnerAccess_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    mutation_externalAccess_cancelPartnerAccess_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    mutation_externalAccess_cancelPartnerAccess_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    mutation_externalAccess_cancelPartnerAccess_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    mutation_externalAccess_cancelPartnerAccess_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    mutation_externalAccess_cancelPartnerAccess_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    mutation_externalAccess_cancelPartnerAccess_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    mutation_externalAccess_cancelPartnerAccess_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    mutation_externalAccess_cancelPartnerAccess_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    mutation_externalAccess_cancelPartnerAccess_parser.set_defaults(func=createRequest,operation_name='mutation.externalAccess.cancelPartnerAccess')

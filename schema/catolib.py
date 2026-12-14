#!/usr/bin/python
import datetime
import json
import ssl
import sys
import time
import urllib.parse
import urllib.request
import logging
from optparse import OptionParser
import os
import sys
import copy
import concurrent.futures
import threading
from functools import lru_cache
import traceback
import re
import shutil

# Import shared utilities
from catocli.Utils.graphql_utils import (
    loadJSON,
    renderCamelCase,
    generateGraphqlPayload as shared_generateGraphqlPayload,
    renderArgsAndFields,
    postProcessBareComplexFields
)

# Increase recursion limit and enable threading-safe operations
sys.setrecursionlimit(5000)
thread_local = threading.local()

# Adjust the Python path to include the parent directory for module discovery
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

api_call_count = 0
start = datetime.datetime.now()
catoApiIntrospection = {
    "enums": {},
    "scalars": {},
    "objects": {},
    "input_objects": {},
    "unions": {},
    "interfaces": {},
    "unknowns": {}
}
catoApiSchema = {
    "query": {},
    "mutation": {}
}

# Thread-safe locks
schema_lock = threading.RLock()
file_write_lock = threading.RLock()

# Config-driven field exclusions per operation path (read-only after import).
# Maps a dotted operation name to field names stripped from its generated
# selection (and therefore from its hoisted arguments), e.g.
# {"query.groups.groupList": ["members"]} — see clisettings.json.
operationFieldExclusions = loadJSON("../catocli/clisettings.json", __file__).get("operationFieldExclusions", {})

def initParser():
    # Process options
    parser = OptionParser()
    parser.add_option("-P", dest="prettify", action="store_true", help="Prettify output")
    parser.add_option("-p", dest="print_entities", action="store_true", help="Print entity records")
    parser.add_option("-v", dest="verbose", action="store_true", help="Print debug info")
    parser.add_option("--schema-only", dest="schema_only", action="store_true",
                      help="importSchema.py: regenerate GraphQL artifacts only, skipping the "
                           "geonames site-location DB rebuild (fast schema/exclusion refresh)")
    parser.add_option("--include-rollout", action="store_true", default=False,
                      help="Include @rollout response fields in exported GraphQL payloads")
    (options, args) = parser.parse_args()
    
    # Get credentials from profile
    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
    from catocli.Utils.profile_manager import ProfileManager
    profile_manager = ProfileManager()
    
    # Try to migrate from environment variables first
    profile_manager.migrate_from_environment()
    
    credentials = profile_manager.get_credentials()
    if not credentials:
        print("No Cato CLI profile configured.")
        print("Run 'catocli configure set' to set up your credentials.")
        exit(1)
    
    if not credentials.get('cato_token') or not credentials.get('account_id'):
        profile_name = profile_manager.get_current_profile()
        print(f"Profile '{profile_name}' is missing required credentials.")
        print(f"Run 'catocli configure set --profile {profile_name}' to update your credentials.")
        exit(1)
    
    options.api_key = credentials['cato_token']
    options.account_id = credentials['account_id']
    options.endpoint = credentials.get('endpoint', 'https://api.catonetworks.com/api/v1/graphql2')
    
    if options.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    else:
        logging.getLogger().setLevel(logging.INFO)
    return options

# loadJSON is imported from shared utilities

def writeFile(fileName, data):
    with file_write_lock:
        # Ensure directory exists
        os.makedirs(os.path.dirname(fileName), exist_ok=True)
        
        # Write file directly
        with open(fileName, "w") as file:
            file.write(data)

def openFile(fileName, readMode="rt"):
    try:
        with open(fileName, readMode) as f:
            fileTxt = f.read()
        return fileTxt
    except:
        # print('[ERROR] File path "'+fileName+'" in csv not found, or script unable to read.')
        exit()

def extract_comments_from_example_file(file_content):
    """
    Extract comments from example markdown file.
    Returns both markdown headers and comments inside bash code blocks, deduplicated.
    """
    comments = []
    lines = file_content.split('\n')
    in_bash_block = False
    seen_comments = set()
    
    for line in lines:
        # Check for markdown headers (lines starting with #)
        if line.strip().startswith('# ') and not in_bash_block:
            comment = line.strip()
            if comment not in seen_comments:
                comments.append(comment)
                seen_comments.add(comment)
        
        # Check for bash code block start/end
        if line.strip() == '```bash':
            in_bash_block = True
            continue
        elif line.strip() == '```':
            in_bash_block = False
            continue
        
        # Extract comments inside bash blocks
        if in_bash_block and line.strip().startswith('# '):
            comment = line.strip()
            if comment not in seen_comments:
                comments.append(comment)
                seen_comments.add(comment)
    
    return comments

def cleanupBuildArtifacts():
    """
    Clean up previous build artifacts before schema rebuild.
    Deletes:
    - All files in models directory
    - All files in queryPayloads directory
    - All mutation_ and query_ parser directories
    """
    print("• Cleaning up previous build artifacts...")
    
    # Delete all files in models directory
    models_dir = "../models"
    if os.path.exists(models_dir):
        for filename in os.listdir(models_dir):
            filepath = os.path.join(models_dir, filename)
            if os.path.isfile(filepath):
                os.remove(filepath)
        print(f"  - Cleaned {models_dir}")
    
    # Delete all files in queryPayloads directory
    payloads_dir = "../queryPayloads"
    if os.path.exists(payloads_dir):
        for filename in os.listdir(payloads_dir):
            filepath = os.path.join(payloads_dir, filename)
            if os.path.isfile(filepath):
                os.remove(filepath)
        print(f"  - Cleaned {payloads_dir}")
    
    # Delete all mutation_ and query_ parser directories
    parsers_dir = "../catocli/parsers"
    if os.path.exists(parsers_dir):
        for dirname in os.listdir(parsers_dir):
            if dirname.startswith("mutation_") or dirname.startswith("query_"):
                dirpath = os.path.join(parsers_dir, dirname)
                if os.path.isdir(dirpath):
                    shutil.rmtree(dirpath)
        print(f"  - Cleaned parser directories")

############ parsing schema - THREADED VERSION ############

def isChildOperationParent(field, parent_names, namespace_types):
    """Recognize configured namespaces at the query root as well as below it.

    A namespace type should not also need a separate root field-name entry.
    Unwrap NON_NULL/LIST wrappers before consulting the type configuration.
    """
    field_type = field["type"]
    while field_type.get("ofType") is not None:
        field_type = field_type["ofType"]
    return field["name"] in parent_names or field_type.get("name") in namespace_types


def parseSchema(schema):
    """Multi-threaded schema parsing with recursion depth management"""
    print("  - Loading settings and initializing...")
    
    # Load settings to get childOperationParent and childOperationObjects configuration
    settings = loadJSON("../catocli/clisettings.json", __file__)
    childOperationParent = settings.get("childOperationParent", {})
    childOperationObjects = settings.get("childOperationObjects", {})
    childOperationLeafObjects = settings.get("childOperationLeafObjects", {})
    
    mutationOperationsTMP = {}
    queryOperationsTMP = {}
    
    print(f"• Processing {len(schema['data']['__schema']['types'])} schema types...")
    
    # Process all types - this part stays sequential as it's fast and needs to be done first
    for i, type_obj in enumerate(schema["data"]["__schema"]["types"]):
        if type_obj["kind"] == "ENUM":
            catoApiIntrospection["enums"][type_obj["name"]] = copy.deepcopy(type_obj)
        elif type_obj["kind"] == "SCALAR":
            catoApiIntrospection["scalars"][type_obj["name"]] = copy.deepcopy(type_obj)
        elif type_obj["kind"] == "INPUT_OBJECT":
            catoApiIntrospection["input_objects"][type_obj["name"]] = copy.deepcopy(type_obj)
        elif type_obj["kind"] == "INTERFACE":
            catoApiIntrospection["interfaces"][type_obj["name"]] = copy.deepcopy(type_obj)
        elif type_obj["kind"] == "UNION":
            catoApiIntrospection["unions"][type_obj["name"]] = copy.deepcopy(type_obj)
        elif type_obj["kind"] == "OBJECT":
            if type_obj["name"] == "Query":
                for field in type_obj["fields"]:
                    if isChildOperationParent(field, childOperationParent, childOperationObjects):
                        queryOperationsTMP[field["name"]] = copy.deepcopy(field)
                    else:
                        catoApiSchema["query"]["query."+field["name"]] = copy.deepcopy(field)
            elif type_obj["name"] == "Mutation":
                for field in type_obj["fields"]:
                    mutationOperationsTMP[field["name"]] = copy.deepcopy(field)
            else:
                catoApiIntrospection["objects"][type_obj["name"]] = copy.deepcopy(type_obj)
    
    print("  - Basic types processed")
    
    # Process child operations in parallel
    print("  - Processing child operations...")
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
        query_futures = []
        mutation_futures = []
        
        # Submit query operations
        for queryType in queryOperationsTMP:
            parentQueryOperationType = copy.deepcopy(queryOperationsTMP[queryType])
            future = executor.submit(
                getChildOperations,
                "query",
                parentQueryOperationType,
                parentQueryOperationType,
                "query." + queryType,
                childOperationObjects,
                childOperationLeafObjects
            )
            query_futures.append((queryType, future))
        
        # Submit mutation operations
        for mutationType in mutationOperationsTMP:
            parentMutationOperationType = copy.deepcopy(mutationOperationsTMP[mutationType])
            future = executor.submit(
                getChildOperations,
                "mutation",
                parentMutationOperationType,
                parentMutationOperationType,
                "mutation." + mutationType,
                childOperationObjects,
                childOperationLeafObjects
            )
            mutation_futures.append((mutationType, future))
        
        # Wait for completion
        for queryType, future in query_futures:
            try:
                future.result(timeout=120)
            except Exception as e:
                print(f"ERROR processing query {queryType}: {e}")
        
        for mutationType, future in mutation_futures:
            try:
                future.result(timeout=120)
            except Exception as e:
                print(f"ERROR processing mutation {mutationType}: {e}")
    
    print("  - Child operations processed")
    
    # Process final operations with parallel execution
    print("• Processing final operations...")
    operation_items = []
    for operationType in catoApiSchema:
        for operationName in catoApiSchema[operationType]:
            operation_items.append((operationType, operationName))
    
    print(f"  - Processing {len(operation_items)} operations...")
    
    # Process operations in batches to prevent memory issues
    batch_size = 10
    for i in range(0, len(operation_items), batch_size):
        batch = operation_items[i:i+batch_size]
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
            futures = []
            for operationType, operationName in batch:
                future = executor.submit(processOperation, operationType, operationName)
                futures.append((operationType, operationName, future))
            
            # Wait for batch completion
            for operationType, operationName, future in futures:
                try:
                    future.result(timeout=180)
                    print(f"  - Processed {operationName}")
                except Exception as e:
                    print(f"ERROR processing {operationName}: {e}")
                    traceback.print_exc()

def processOperation(operationType, operationName):
    """Process a single operation - thread-safe"""
    try:
        with schema_lock:
            operation_data = copy.deepcopy(catoApiSchema[operationType][operationName])
        
        childOperations = operation_data.get("childOperations", {}).keys() if "childOperations" in operation_data else []
        
        # Process with recursion depth tracking and pass operation name for filtering
        parsedOperation = parseOperationWithDepthTracking(operation_data, childOperations, max_depth=50, operation_path=operationName)
        parsedOperation = getOperationArgs(parsedOperation["type"]["definition"], parsedOperation)
        parsedOperation["path"] = operationName
        renameNestedAccountVariables(parsedOperation)
        
        for argName in parsedOperation["args"]:
            arg = parsedOperation["args"][argName]
            parsedOperation["operationArgs"][arg["varName"]] = arg
        
        # Include child operation arguments and field arguments in operationArgs for README generation
        # This is needed so that README generation shows all arguments including:
        # 1. Child operation arguments like storyInput (for query.xdr.stories)
        # 2. Field arguments like siteIDs and userIDs (for query.accountSnapshot)
        def addAllOperationArgs(data, operationArgs):
            """Recursively add child operation arguments and field arguments to operationArgs"""
            if isinstance(data, dict):
                # Handle child operations (like in query.xdr.stories)
                if "childOperations" in data:
                    for childName, childOp in data["childOperations"].items():
                        if isinstance(childOp, dict) and "args" in childOp:
                            for argName, arg in childOp["args"].items():
                                # Use the arg's varName as the key to match how main args are stored
                                operationArgs[arg["varName"]] = arg
                        # Recursively process nested child operations
                        addAllOperationArgs(childOp, operationArgs)
                
                # Handle field arguments (like siteIDs in sites field, userIDs in users field)
                # Add null checks to prevent AttributeError
                if ("type" in data and 
                    "definition" in data["type"] and 
                    "fields" in data["type"]["definition"] and 
                    data["type"]["definition"]["fields"] is not None):
                    
                    for fieldName, field in data["type"]["definition"]["fields"].items():
                        if isinstance(field, dict) and "args" in field:
                            for argName, arg in field["args"].items():
                                # Use the arg's varName as the key to match how main args are stored
                                operationArgs[arg["varName"]] = arg
                        # Recursively process nested fields
                        addAllOperationArgs(field, operationArgs)
        
        # Add child operation arguments and field arguments to operationArgs
        addAllOperationArgs(parsedOperation, parsedOperation["operationArgs"])
        markOptionalResponseArguments(parsedOperation, operationName)
        
        parsedOperation["variablesPayload"] = generateExampleVariables(parsedOperation)
        
        # Write files with thread-safe locking
        writeFile("../models/"+operationName+".json", json.dumps(parsedOperation, indent=4, sort_keys=True))
        
        # Create a wrapper for renderArgsAndFields that passes None for custom_client
        def schema_renderArgsAndFields(response_arg_str, variables_obj, cur_operation, definition, operation_name, indent, dynamic_operation_args=None):
            return renderArgsAndFields(response_arg_str, variables_obj, cur_operation, definition, operation_name, indent, dynamic_operation_args, None)
        
        payload = shared_generateGraphqlPayload(parsedOperation["variablesPayload"], parsedOperation, operationName, schema_renderArgsAndFields)
        writeFile("../queryPayloads/"+operationName+".json", json.dumps(payload, indent=4, sort_keys=True))
        writeFile("../queryPayloads/"+operationName+".txt", payload["query"])
        
    except Exception as e:
        print(f"Error in processOperation {operationName}: {e}")
        raise


def markOptionalResponseArguments(operation, operation_name):
    """Arguments on nested response fields are required only when selecting them.

    Keep arguments on the command path and its immediate selection unchanged.
    In particular, listing entities must not require inputs for their nested
    detail fields (for example Group.members inside groupList.items).
    """
    command_depth = len(operation_name.split(".")) - 2

    def visit(node, depth):
        fields = (node.get("type", {}).get("definition") or {}).get("fields") or {}
        for field in fields.values():
            field_depth = depth + 1
            if field_depth > command_depth + 1:
                for argument in (field.get("args") or {}).values():
                    name = argument["varName"]
                    if argument.get("required") and name in operation["operationArgs"]:
                        argument_copy = copy.deepcopy(operation["operationArgs"][name])
                        argument_copy["requiredForOperation"] = False
                        operation["operationArgs"][name] = argument_copy
            visit(field, field_depth)

    visit(operation, 0)


def renameNestedAccountVariables(operation):
    """Keep nested account arguments separate from the CLI account context."""
    if operation.get("path") != "mutation.accountManagement.removeAccount":
        return

    def visit(value):
        if isinstance(value, dict):
            for item in value.values():
                if isinstance(item, dict) and item.get("path") == "removeAccount.accountId":
                    old_var_name = item.get("varName", "accountId")
                    new_var_name = "accountIdToRemove"
                    item["varName"] = new_var_name
                    for key in ("requestStr", "responseStr"):
                        if key in item:
                            item[key] = item[key].replace(
                                f"${old_var_name}", f"${new_var_name}"
                            )
                visit(item)
        elif isinstance(value, list):
            for item in value:
                visit(item)

    visit(operation)

def parseOperationWithDepthTracking(curOperation, childOperations, max_depth=50, operation_path=None):
    """Parse operation with recursion depth tracking to prevent stack overflow"""
    if not hasattr(thread_local, 'depth'):
        thread_local.depth = 0
    
    thread_local.depth += 1
    
    try:
        if thread_local.depth > max_depth:
            print(f"WARNING: Max recursion depth {max_depth} reached, truncating...")
            return curOperation
        
        return parseOperation(curOperation, childOperations, operation_path)
    finally:
        thread_local.depth -= 1

@lru_cache(maxsize=1000)
def getOfTypeWithCache(type_kind, type_name, oftype_name, parent_param_path):
    """Cached version of getOfType for commonly accessed types"""
    # This is a simplified version - implement full caching if needed
    pass

def getChildOperations(operationType, curType, parentType, parentPath, childOperationObjects, childOperationLeafObjects=None):
    """Thread-safe version of getChildOperations"""
    # Parse fields for nested args to map out all child operations
    childOperationLeafObjects = childOperationLeafObjects or {}
    if "childOperations" not in parentType:
        parentType["childOperations"] = {}
    
    curOfType = None
    if "kind" in curType:
        curOfType = copy.deepcopy(catoApiIntrospection[curType["kind"].lower() + "s"][curType["name"]])
    elif "type" in curType and curType["type"]["ofType"]==None:
        curOfType = copy.deepcopy(catoApiIntrospection[curType["type"]["kind"].lower() + "s"][curType["type"]["name"]])
    elif "type" in curType and curType["type"]["ofType"]["ofType"]==None:
        curOfType = copy.deepcopy(catoApiIntrospection[curType["type"]["ofType"]["kind"].lower() + "s"][curType["type"]["ofType"]["name"]])
    elif "type" in curType and curType["type"]["ofType"]["ofType"]["ofType"]==None:
        curOfType = copy.deepcopy(catoApiIntrospection[curType["type"]["ofType"]["ofType"]["kind"].lower() + "s"][curType["type"]["ofType"]["ofType"]["name"]])
    elif "type" in curType and curType["type"]["ofType"]["ofType"]["ofType"]["ofType"]==None:
        curOfType = copy.deepcopy(catoApiIntrospection[curType["type"]["ofType"]["ofType"]["ofType"]["kind"].lower() + "s"][curType["type"]["ofType"]["ofType"]["ofType"]["name"]])
    else:
        curOfType = copy.deepcopy(catoApiIntrospection[curType["type"]["ofType"]["ofType"]["ofType"]["ofType"]["kind"].lower() + "s"][curType["type"]["ofType"]["ofType"]["ofType"]["ofType"]["name"]])
    
    hasChildren = False
    
    if "fields" in curOfType and curOfType["fields"] != None:
        parentFields = []
        for field in curOfType["fields"]:
            curFieldObject = copy.deepcopy(field)
            is_leaf_wrapper = ((curFieldObject["name"] in childOperationLeafObjects) or
                               (curOfType["name"] in childOperationLeafObjects))
            if is_leaf_wrapper:
                # Terminal wrapper: force this field into the operation path as a child,
                # but STOP recursion so all of its sub-fields (even arg-bearing ones like
                # category/type/os/...) render together inside this single operation
                # instead of each becoming its own command.
                hasChildren = True
                curParentType = copy.deepcopy(parentType)
                curFieldObject["args"] = getNestedArgDefinitions(curFieldObject["args"], curFieldObject["name"], None, None)
                curParentType["childOperations"][curFieldObject["name"]] = curFieldObject
                with schema_lock:
                    catoApiSchema[operationType][parentPath + "." + curFieldObject["name"]] = curParentType
            elif (("args" in curFieldObject and len(curFieldObject["args"])>0) or
                (curFieldObject["name"] in childOperationObjects) or
                (curOfType["name"] in childOperationObjects)):
                hasChildren = True
                curParentType = copy.deepcopy(parentType)
                curFieldObject["args"] = getNestedArgDefinitions(curFieldObject["args"], curFieldObject["name"], None, None)
                curParentType["childOperations"][curFieldObject["name"]] = curFieldObject
                getChildOperations(operationType, curFieldObject, curParentType, parentPath + "." + curFieldObject["name"], childOperationObjects, childOperationLeafObjects)
    
    if not hasChildren:
        with schema_lock:
            catoApiSchema[operationType][parentPath] = parentType

# Import all other functions from the original catolib.py with thread-safety improvements
# (I'm including the key functions here, but in practice you'd want to copy all functions)

def buildGqlTypeString(kind, baseName):
    """Reconstruct a GraphQL type signature from an ordered wrapper `kind` list.

    `kind` is ordered outermost-to-innermost, e.g. a GraphQL type of
    `[[AppStatsFilter!]!]` is represented as
    ["LIST","NON_NULL","LIST","NON_NULL","INPUT_OBJECT"]. Walking the list:
    LIST wraps the remainder in brackets, NON_NULL appends `!`, and the first
    base kind (SCALAR/ENUM/INPUT_OBJECT/OBJECT/INTERFACE/UNION) terminates with
    `baseName`. This correctly handles arbitrary nesting; the previous logic
    only ever emitted a single `[...]` level and silently flattened nested
    lists (breaking appStats/eventsTimeSeries advancedFilters).
    """
    if not isinstance(kind, list):
        # Legacy scalar form: a bare "NON_NULL" string means required.
        return baseName + ("!" if kind == "NON_NULL" else "")

    def build(i):
        if i >= len(kind):
            return baseName
        k = kind[i]
        if k == "LIST":
            return "[" + build(i + 1) + "]"
        if k == "NON_NULL":
            return build(i + 1) + "!"
        # Base type kind reached (SCALAR/ENUM/INPUT_OBJECT/OBJECT/...).
        return baseName

    return build(0)


def getNestedArgDefinitions(argsAry, parentParamPath, childOperations, parentFields):
    newArgsList = {}
    for arg in argsAry:
        curParamPath = renderCamelCase(arg["name"]) if (parentParamPath == None or parentParamPath == "") else parentParamPath.replace("___",".") + "." + renderCamelCase(arg["name"])
        if "path" in arg and '.' not in arg["path"]:
            arg["child"] = True
            arg["parent"] = arg["path"]
        arg["type"] = getOfType(arg["type"], { "non_null": False, "kind": [], "name": None }, curParamPath, childOperations, parentFields)
        arg["path"] = curParamPath
        arg["id_str"] = curParamPath.replace(".","___")
        if isinstance(arg["type"]["kind"], list):
            arg["required"] = True if arg["type"]["kind"][0] == "NON_NULL" else False
        else:
            arg["required"] = True if arg["type"]["kind"] == "NON_NULL" else False
        if "SCALAR" in arg["type"]["kind"] or "ENUM" in arg["type"]["kind"]:
            arg["varName"] = renderCamelCase(arg["name"])
        else:
            arg["varName"] = renderCamelCase(arg["type"]["name"])
        arg["responseStr"] = arg["name"] + ":$" + arg["varName"] + " "
        arg["requestStr"] = "$" + arg["varName"] + ":" + buildGqlTypeString(arg["type"]["kind"], arg["type"]["name"]) + " "
        newArgsList[arg["id_str"]] = arg
    return newArgsList

def getNestedInterfaceDefinitions(possibleTypesAry, parentParamPath, childOperations, parentFields, operation_path=None):
    """Thread-safe version of interface definitions processing"""
    curInterfaces = {}
    for possibleType in possibleTypesAry:
        if possibleType["kind"] == "OBJECT":
            curInterfaces[possibleType["name"]] = copy.deepcopy(catoApiIntrospection["objects"][possibleType["name"]])
    
    for interfaceName in curInterfaces:
        curInterface = curInterfaces[interfaceName]
        curParamPath = "" if (parentParamPath == None) else parentParamPath + curInterface["name"] + "___"
        # Pass fieldTypes from thread-local storage
        active_fieldTypes = thread_local.fieldTypes if hasattr(thread_local, 'fieldTypes') else None
        if "fields" in curInterface and curInterface["fields"] != None and curInterface["name"] != "CatoEndpointUser":
            curInterface["fields"] = getNestedFieldDefinitions(copy.deepcopy(curInterface["fields"]), curParamPath, childOperations, parentFields, curInterface["name"], operation_path, active_fieldTypes)
        if "inputFields" in curInterface and curInterface["inputFields"] != None:
            curInterface["inputFields"] = getNestedFieldDefinitions(copy.deepcopy(curInterface["inputFields"]), curParamPath, childOperations, parentFields, curInterface["name"], operation_path, active_fieldTypes)
        if "interfaces" in curInterface and curInterface["interfaces"] != None:
            curInterface["interfaces"] = getNestedInterfaceDefinitions(copy.deepcopy(curInterface["interfaces"]), parentParamPath, childOperations, parentFields, operation_path)
        if "possibleTypes" in curInterface and curInterface["possibleTypes"] != None:
            curInterface["possibleTypes"] = getNestedInterfaceDefinitions(copy.deepcopy(curInterface["possibleTypes"]), parentParamPath, childOperations, parentFields, operation_path)
    
    return curInterfaces

def generateExampleVariables(operation):
    """Generate example variables for operation"""
    variablesObj = {}
    root_account_paths = {
        arg.get("path")
        for arg in operation.get("args", {}).values()
        if arg.get("name", "").lower() in {"accountid", "account_id"}
    }
    for argName in operation["operationArgs"]:
        arg = operation["operationArgs"][argName]
        if (
            arg.get("path") in root_account_paths
            and arg.get("name", "").lower() in {"accountid", "account_id"}
        ):
            continue
        variablesObj[arg["varName"]] = parseNestedArgFields(arg)

    return variablesObj

def writeCliDriver(catoApiSchema):
    """Write CLI driver - thread-safe implementation"""
    parsersIndex = {}
    for operationType in catoApiSchema:
        for operation in catoApiSchema[operationType]:
            operationNameAry = operation.split(".")
            # Skip eventsFeed - it's handled as a custom parser
            if operationNameAry[1] == "eventsFeed":
                continue
            parsersIndex[operationNameAry[0]+"_"+operationNameAry[1]] = True
    parsers = sorted(list(parsersIndex.keys()))

    cliDriverStr = """
import os
import argparse
import json
import catocli
try:
    import argcomplete
    ARGCOMPLETE_AVAILABLE = True
except ImportError:
    ARGCOMPLETE_AVAILABLE = False
from graphql_client import Configuration
from graphql_client.api_client import ApiException
from ..parsers.customParserApiClient import get_help
from .profile_manager import get_profile_manager
from .version_checker import check_for_updates, force_check_updates
import traceback
import sys
sys.path.insert(0, 'vendor')
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
# Initialize profile manager
profile_manager = get_profile_manager()
CATO_DEBUG = bool(os.getenv("CATO_DEBUG", False))
from ..parsers.raw import raw_parse
from ..parsers.custom import custom_parse
from ..parsers.custom_private import private_parse
from ..parsers.custom.query_siteLocation import query_siteLocation_parse
from ..parsers.custom.query_appCategory import query_appCategory_parse
from ..parsers.custom.query_eventsFeed import query_eventsFeed_parse
from .help_formatter import CustomSubparserHelpFormatter
from .cliutils import load_cli_settings
"""
    for parserName in parsers:
        cliDriverStr += "from ..parsers."+parserName+" import "+parserName+"_parse\n"

    cliDriverStr += """
def show_version_info(args, configuration=None):
    print(f"catocli version {catocli.__version__}")
    
    if not args.current_only:
        if args.check_updates:
            # Force check for updates
            is_newer, latest_version, source = force_check_updates()
        else:
            # Regular check (uses cache)
            is_newer, latest_version, source = check_for_updates(show_if_available=False)
        
        if latest_version:
            if is_newer:
                print(f"Latest version: {latest_version} (from {source}) - UPDATE AVAILABLE!")
                print()
                print("To upgrade, run:")
                print("pip install --upgrade catocli")
            else:
                print(f"Latest version: {latest_version} (from {source}) - You are up to date!")
        else:
            print("Unable to check for updates (check your internet connection)")
    return [{"success": True, "current_version": catocli.__version__, "latest_version": latest_version if not args.current_only else None}]
        
def get_configuration(skip_api_key=False, endpoint_override=None, api_token_override=None, account_id_override=None):
    configuration = Configuration()
    configuration.verify_ssl = False
    configuration.debug = CATO_DEBUG
    configuration.version = "{}".format(catocli.__version__)
    
    # Check if override parameters are provided
    if api_token_override or endpoint_override or account_id_override:
        # Validate that if endpoint or api_token is provided, all three must be provided
        if (endpoint_override or api_token_override) and not (endpoint_override and api_token_override and account_id_override):
            print("ERROR: When using --endpoint or --api-token, you must provide all three: --endpoint, --api-token, and --accountID.")
            exit(1)
        
        # If only accountID is provided (MSP/reseller scenario) or all three are provided
        if account_id_override:
            # Use overrides if provided
            configuration.host = endpoint_override if endpoint_override else None
            configuration.accountID = account_id_override if account_id_override else None
            
            # If api_token is provided, use it; otherwise we'll try to get it from profile
            if api_token_override and not skip_api_key:
                configuration.api_key["x-api-key"] = api_token_override
            
            # If any override is partial, try to fill in from profile
            if not configuration.host or not configuration.accountID or (not api_token_override and not skip_api_key):
                # Try to migrate from environment variables first
                profile_manager.migrate_from_environment()
                
                # Get credentials from profile to fill in missing values
                credentials = profile_manager.get_credentials()
                if not credentials:
                    print("No Cato CLI profile configured and not all override parameters provided.")
                    print("Run 'catocli configure set' to set up your credentials or provide all required overrides.")
                    exit(1)
                
                # Fill in missing values from profile
                if not configuration.host:
                    configuration.host = credentials['endpoint']
                if not configuration.accountID:
                    configuration.accountID = credentials['account_id']
                if not api_token_override and not skip_api_key:
                    configuration.api_key["x-api-key"] = credentials['cato_token']
        else:
            # Should not reach here, but handle gracefully
            print("ERROR: Invalid combination of override parameters.")
            exit(1)
    else:
        # No overrides, use profile credentials as before
        # Try to migrate from environment variables first
        profile_manager.migrate_from_environment()
        
        # Get credentials from profile
        credentials = profile_manager.get_credentials()
        if not credentials:
            print("No Cato CLI profile configured.")
            print("Run 'catocli configure set' to set up your credentials.")
            exit(1)

        if not credentials.get('cato_token') or not credentials.get('account_id'):
            profile_name = profile_manager.get_current_profile()
            print(f"Profile '{profile_name}' is missing required credentials.")
            print(f"Run 'catocli configure set --profile {profile_name}' to update your credentials.")
            exit(1)
        
        # Use standard endpoint from profile for regular API calls
        configuration.host = credentials['endpoint']
            
        # Only set API key if not using custom headers file
        # (Private settings are handled separately in createPrivateRequest)
        if not skip_api_key:
            configuration.api_key["x-api-key"] = credentials['cato_token']
        configuration.accountID = credentials['account_id']
    
    return configuration

defaultReadmeStr = \"""
The Cato CLI is a command-line interface tool designed to simplify the management and automation of Cato Networks' configurations and operations. 
It enables users to interact with Cato's API for tasks such as managing Cato Management Application (CMA) site and account configurations, security policies, retrieving events, etc.\n\n
For assistance in generating syntax for the cli to perform various operations, please refer to the Cato API Explorer application.\n\n
https://github.com/catonetworks/cato-api-explorer
\"""

parser = argparse.ArgumentParser(prog='catocli', usage='%(prog)s <operationType> <operationName> [options]', description=defaultReadmeStr)
parser.add_argument('--version', action='version', version=catocli.__version__)
parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Required if --api-token is provided.')
parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Required if --api-token is provided.')
subparsers = parser.add_subparsers()

# Version command - enhanced with update checking
version_parser = subparsers.add_parser('version', help='Show version information and check for updates')
version_parser.add_argument('--check-updates', action='store_true', help='Force check for updates (ignores cache)')
version_parser.add_argument('--current-only', action='store_true', help='Show only current version')
version_parser.set_defaults(func=show_version_info)

custom_parsers = custom_parse(subparsers)
private_parsers = private_parse(subparsers)
raw_parsers = subparsers.add_parser('raw', help='Raw GraphQL', usage=get_help("raw"))
raw_parser = raw_parse(raw_parsers)
query_parser = subparsers.add_parser('query', help='Query', usage='catocli query <operationName> [options]', formatter_class=CustomSubparserHelpFormatter)
query_subparsers = query_parser.add_subparsers(description='Available query operations:', help='Use catocli query <operation> -h for detailed help on each operation')
query_siteLocation_parser = query_siteLocation_parse(query_subparsers)
query_appCategory_parser = query_appCategory_parse(query_subparsers)
query_eventsFeed_parser = query_eventsFeed_parse(query_subparsers)
mutation_parser = subparsers.add_parser('mutation', help='Mutation', usage='catocli mutation <operationName> [options]', formatter_class=CustomSubparserHelpFormatter)
mutation_subparsers = mutation_parser.add_subparsers(description='Available mutation operations:', help='Use catocli mutation <operation> -h for detailed help on each operation')

"""
    for parserName in parsers:
        cliDriverStr += parserName+"_parser = "+parserName+"_parse("+parserName.split("_")[0]+"_subparsers)\n"

    cliDriverStr += """

# Enable argcomplete for tab completion at module level
if ARGCOMPLETE_AVAILABLE:
    argcomplete.autocomplete(parser) 

def parse_headers(header_strings):
    headers = {}
    if header_strings:
        for header_string in header_strings:
            if ':' not in header_string:
                print(f"ERROR: Invalid header format '{header_string}'. Use 'Key: Value' format.")
                exit(1)
            key, value = header_string.split(':', 1)
            headers[key.strip()] = value.strip()
    return headers

def parse_headers_from_file(file_path):
    headers = {}
    try:
        with open(file_path, 'r') as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                if ':' not in line:
                    print(f"ERROR: Invalid header format in {file_path} at line {line_num}: '{line}'. Use 'Key: Value' format.")
                    exit(1)
                key, value = line.split(':', 1)
                headers[key.strip()] = value.strip()
    except FileNotFoundError:
        print(f"ERROR: Headers file '{file_path}' not found.")
        exit(1)
    except IOError as e:
        print(f"ERROR: Could not read headers file '{file_path}': {e}")
        exit(1)
    return headers

def is_mutation_command(args_list):
    # Check if the command is a mutation command
    if not args_list:
        return False
    
def main(args=None):
    # Check if no arguments provided or help is requested
    if args is None:
        args = sys.argv[1:]

    # Show version check when displaying help or when no command specified
    if not args or '-h' in args or '--help' in args:
        # Check for updates in background (non-blocking)
        try:
            check_for_updates(show_if_available=True)
        except Exception:
            # Don't let version check interfere with CLI operation
            pass

    args = parser.parse_args(args=args)
    try:
        # Check if a subcommand/function was provided
        if not hasattr(args, 'func'):
            print('Missing subcommand. Use -h or --help for available commands.')
            exit(1)
        
        # Skip authentication for configure commands
        if hasattr(args.func, '__module__') and 'configure' in str(args.func.__module__):
            response = args.func(args, None)
        else:
            # Check if using headers file to determine if we should skip API key
            # Note: Private settings should NOT affect regular API calls - only private commands
            using_headers_file = hasattr(args, 'headers_file') and args.headers_file
            
            # Get override parameters from command line arguments
            endpoint_override = getattr(args, 'endpoint', None)
            api_token_override = getattr(args, 'api_token', None)
            account_id_override = getattr(args, 'accountID_override', None)
            
            # Get configuration from profiles with overrides
            configuration = get_configuration(
                skip_api_key=using_headers_file,
                endpoint_override=endpoint_override,
                api_token_override=api_token_override,
                account_id_override=account_id_override
            )
            
            # Parse custom headers if provided
            custom_headers = {}
            if hasattr(args, 'headers') and args.headers:
                custom_headers.update(parse_headers(args.headers))
            if hasattr(args, 'headers_file') and args.headers_file:
                custom_headers.update(parse_headers_from_file(args.headers_file))
            if custom_headers:
                configuration.custom_headers.update(custom_headers)
            # Handle account ID override (applies to all commands except raw)
            # Note: This handles the legacy -accountID argument that some commands have
            if args.func.__name__ not in ["createRawRequest"]:
                if hasattr(args, 'accountID') and args.accountID is not None:
                    # Command line override takes precedence
                    configuration.accountID = args.accountID
                # Otherwise use the account ID from the profile or --account-id override (already set in get_configuration)
            if getattr(args, 'stdout', False):
                # Keep export progress/status prints off the real stdout so the
                # data JSON (written to sys.__stdout__ by writeDataToFile) stays
                # clean, parseable JSON. Restore stdout afterward.
                _saved_stdout = sys.stdout
                sys.stdout = sys.stderr
                try:
                    response = args.func(args, configuration)
                finally:
                    sys.stdout = _saved_stdout
            else:
                response = args.func(args, configuration)

        summary = response[0] if isinstance(response, list) and response else response
        failed = isinstance(response, ApiException) or (
            isinstance(summary, dict) and summary.get("success") is False
        )
        exit_code = 1 if failed else 0

        # --stdout exports already emitted the data JSON to stdout via
        # writeDataToFile; send the run summary to stderr so stdout stays clean,
        # parseable JSON for a caller to capture.
        if getattr(args, 'stdout', False):
            if response is not None and type(response) != ApiException:
                summary = response[0] if isinstance(response, list) and response else response
                print(json.dumps(summary, sort_keys=True, indent=4), file=sys.stderr)
            return exit_code

        if type(response) == ApiException:
            print("ERROR! Status code: {}".format(response.status))
            print(response)
        else:
            if response!=None:
                # Check if this is CSV output
                if (isinstance(response, list) and len(response) > 0 and 
                    isinstance(response[0], dict) and "__csv_output__" in response[0]):
                    # Print CSV output directly without JSON formatting
                    print(response[0]["__csv_output__"], end='')
                else:
                    # Handle different response formats more robustly
                    if isinstance(response, list) and len(response) > 0:
                        # Standard format: [data, status, headers]
                        # Ensure headers (if present) are serializable
                        response_copy = list(response)
                        if len(response_copy) > 2 and hasattr(response_copy[2], 'items'):
                            # Convert HTTPHeaderDict to dict
                            response_copy[2] = dict(response_copy[2].items())
                        print(json.dumps(response_copy[0], sort_keys=True, indent=4))
                    elif isinstance(response, dict):
                        # Direct dict response
                        print(json.dumps(response, sort_keys=True, indent=4))
                    else:
                        # Fallback: print as-is
                        # Check if response is a tuple/list with headers (like from raw command)
                        if isinstance(response, (list, tuple)) and len(response) > 2:
                            # Just print the data part if it's a raw response tuple
                            print(json.dumps(response[0], sort_keys=True, indent=4))
                        else:
                            print(json.dumps(response, sort_keys=True, indent=4))
            return exit_code
        return exit_code
    except KeyboardInterrupt:
        print('Operation cancelled by user (Ctrl+C).')
        exit(130)  # Standard exit code for SIGINT
    except Exception as e:
        if isinstance(e, AttributeError):
            print('Missing arguments. Usage: catocli <operation> -h')
            if hasattr(args, 'v') and args.v:
                print('ERROR: ',e)
                traceback.print_exc()
        else:
            print('ERROR: ',e)
            traceback.print_exc()
        exit(1)
"""
    with file_write_lock:
        writeFile("../catocli/Utils/clidriver.py", cliDriverStr)
    print("  - CLI driver written successfully")

def writeOperationParsers(catoApiSchema):
    """Write operation parsers - thread-safe implementation"""
    parserMapping = {"query":{},"mutation":{}}
    
    # Load settings to get format-supported operations
    settings = loadJSON("../catocli/clisettings.json")
    csv_supported_operations = settings.get("queryOperationCsvOutput", {})
    format_overrides = settings.get("queryOperationDefaultFormatOverrides", {})
    
    ## Write the raw query parser ##
    cliDriverStr =f"""
from ..customParserApiClient import createRawRequest, get_help

def raw_parse(raw_parser):
    raw_parser.add_argument('json', nargs='?', default='{{}}', help='Query, Variables and opertaionName in JSON format (defaults to empty object if not provided).')
    raw_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    raw_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    raw_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    raw_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    raw_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    raw_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    raw_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    raw_parser.add_argument('-e', '--endpoint', dest='endpoint', help='Override the API endpoint URL (e.g., https://api.catonetworks.com/api/v1/graphql2)')
    raw_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    raw_parser.set_defaults(func=createRawRequest,operation_name='raw')
"""
    parserPath = "../catocli/parsers/raw"
    if not os.path.exists(parserPath):
        os.makedirs(parserPath)
    with file_write_lock:
        writeFile(parserPath+"/__init__.py",cliDriverStr)

    ## Write the siteLocation query parser ##
    cliDriverStr =f"""
from ...customParserApiClient import querySiteLocation, get_help

def query_siteLocation_parse(query_subparsers):
    query_siteLocation_parser = query_subparsers.add_parser('siteLocation', 
            help='siteLocation local cli query', 
            usage=get_help("query_siteLocation"))
    query_siteLocation_parser.add_argument('json', nargs='?', default='{{}}', help='Variables in JSON format (defaults to empty object if not provided).')
    query_siteLocation_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    query_siteLocation_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    query_siteLocation_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    query_siteLocation_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    query_siteLocation_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    query_siteLocation_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    query_siteLocation_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    query_siteLocation_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    query_siteLocation_parser.set_defaults(func=querySiteLocation,operation_name='query.siteLocation')
"""
    parserPath = "../catocli/parsers/custom/query_siteLocation"
    if not os.path.exists(parserPath):
        os.makedirs(parserPath)
    with file_write_lock:
        writeFile(parserPath+"/__init__.py",cliDriverStr)

    # Process all operations to create parsers
    for operationType in parserMapping:
        operationAry = catoApiSchema[operationType]
        for operationName in operationAry:
            parserMapping = getParserMapping(parserMapping,operationName,operationName,operationAry[operationName])
    
    # Generate parser files for each operation
    for operationType in parserMapping:
        for operationName in parserMapping[operationType]:
            # Skip eventsFeed - it's handled as a custom parser
            if operationName == "eventsFeed":
                continue
            parserName = operationType+"_"+operationName
            parser = parserMapping[operationType][operationName]
            cliDriverStr = f"""
from ..customParserApiClient import createRequest, get_help
from ...Utils.help_formatter import CustomSubparserHelpFormatter

def {parserName}_parse({operationType}_subparsers):
    {parserName}_parser = {operationType}_subparsers.add_parser('{operationName}', 
            help='{operationName}() {operationType} operation', 
            usage=get_help("{operationType}_{operationName}"), formatter_class=CustomSubparserHelpFormatter)
"""
            if "path" in parser:
                # Check if this operation supports format overrides (CSV, etc.)
                operation_path = parserName.replace("_", ".")
                supports_csv = (operation_path in csv_supported_operations or 
                               (operation_path in format_overrides and 
                                format_overrides[operation_path].get("enabled", False)))
                
                cliDriverStr += f"""
    {parserName}_parser.add_argument('json', nargs='?', default='{{}}', help='Variables in JSON format (defaults to empty object if not provided).')
    {parserName}_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    {parserName}_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    {parserName}_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    {parserName}_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    {parserName}_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    {parserName}_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    {parserName}_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    {parserName}_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    {parserName}_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    {parserName}_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
"""
                # Add format flags for operations with format overrides
                if supports_csv:
                    # Generate appropriate default CSV filename from operation name
                    # Use the full operation name instead of stripping parts to ensure clarity
                    default_csv_name = f"{operationName.lower()}.csv"
                    
                    cliDriverStr += f"""

    {parserName}_parser.add_argument('-f', '--format', choices=['json', 'csv'], help='Output format (default: formatted json, use -raw for original json)')
    {parserName}_parser.add_argument('-raw', '--raw', dest='raw_output', action='store_true', help='Return raw/original JSON format (bypasses default formatting)')
    {parserName}_parser.add_argument('--csv-filename', dest='csv_filename', help='Override CSV file name (default: {default_csv_name})')
    {parserName}_parser.add_argument('--append-timestamp', dest='append_timestamp', action='store_true', help='Append timestamp to the CSV file name')
"""
                
                cliDriverStr += f"    {parserName}_parser.set_defaults(func=createRequest,operation_name='{parserName.replace('_','.')}')"
                cliDriverStr += "\n"
            else:
                cliDriverStr += renderSubParser(parser,operationType+"_"+operationName)
            
            parserPath = "../catocli/parsers/"+parserName
            if not os.path.exists(parserPath):
                os.makedirs(parserPath)
            with file_write_lock:
                writeFile(parserPath+"/__init__.py",cliDriverStr)
    
    print("  - Operation parsers written successfully")

def generate_timeframe_examples(operation_args):
    """
    Generate comprehensive timeFrame examples if the operation has a timeFrame parameter
    
    Returns:
        String containing timeFrame examples section or empty string if no timeFrame parameter
    """
    # Check if this operation has a timeFrame parameter
    has_timeframe = False
    for arg_name, arg_info in operation_args.items():
        if arg_info.get("varName", "").lower() in ["timeframe", "timeFrame"] or arg_info.get("name", "").lower() in ["timeframe", "timeFrame"]:
            has_timeframe = True
            break
    
    if not has_timeframe:
        return ""
    
    return """

#### TimeFrame Parameter Examples

The `timeFrame` parameter supports both relative time ranges and absolute date ranges:

**Relative Time Ranges:**
- "last.PT5M" = Previous 5 minutes
- "last.PT1H" = Previous 1 hour  
- "last.P1D" = Previous 1 day
- "last.P14D" = Previous 14 days
- "last.P1M" = Previous 1 month

**Absolute Date Ranges:**
Format: `"utc.YYYY-MM-{DD/HH:MM:SS--DD/HH:MM:SS}"`

- Single day: "utc.2023-02-{28/00:00:00--28/23:59:59}"  
- Multiple days: "utc.2023-02-{25/00:00:00--28/23:59:59}"  
- Specific hours: "utc.2023-02-{28/09:00:00--28/17:00:00}"
- Across months: "utc.2023-{01-28/00:00:00--02-03/23:59:59}"

"""

def writeReadmes(catoApiSchema):
    """Write README files - thread-safe implementation"""
    parserMapping = {"query":{},"mutation":{}}
    
    ## Write the raw query readme ##
    readmeStr = """
## CATO-CLI - raw.graphql
[Click here](https://api.catonetworks.com/documentation/) for documentation on this operation.

### Usage for raw.graphql

```bash
catocli raw -h

catocli raw <json>

catocli raw --json-file rawGraphqQL.json

catocli raw '{ "query": "query operationNameHere($yourArgument:String!) { field1 field2 }", "variables": { "yourArgument": "string", "accountID": "12345" }, "operationName": "operationNameHere" } '

catocli raw '{
    "query": "mutation operationNameHere($yourArgument:String!) { field1 field2 }",
    "variables": {
        "yourArgument": "string",
        "accountID": "10949"
    },
    "operationName": "operationNameHere"
}'
```

#### Override API endpoint

```bash
catocli raw --endpoint https://custom-api.example.com/graphql '<json>'
```

"""
    parserPath = "../catocli/parsers/raw"
    if not os.path.exists(parserPath):
        os.makedirs(parserPath)
    with file_write_lock:
        writeFile(parserPath+"/README.md",readmeStr)
    
    # Process operations for README generation directly from schema
    for operationType in catoApiSchema:
        for operationName in catoApiSchema[operationType]:
            # Skip operations that don't start with the operation type (these are nested)
            if not operationName.startswith(operationType + "."):
                continue
            
            # Skip eventsFeed - it's handled as a custom parser with custom documentation
            operation_parts = operationName.split(".")[1:]
            if len(operation_parts) > 0 and operation_parts[0] == "eventsFeed":
                continue
                
            operation = catoApiSchema[operationType][operationName]
            
            # Get example from operation directly or from payload files
            example = operation.get("variablesPayload", {})
            if not example:
                payload_file_path = f"../queryPayloads/{operationName}.json"
                try:
                    payload_data = loadJSON(payload_file_path)
                    if "variables" in payload_data:
                        example = payload_data["variables"]
                except Exception as e:
                    # If payload file doesn't exist or has issues, use empty dict
                    pass
            
            # Create parser object
            parser = {
                "path": operationName,
                "args": {},
                "example": example
            }
            
            # Load operation arguments from the model file instead of schema
            try:
                model_file_path = f"../models/{operationName}.json"
                model_data = loadJSON(model_file_path, __file__)
                operationArgs = model_data.get("operationArgs", {})
                
                for argName in operationArgs:
                    arg = operationArgs[argName]
                    values = []
                    if "definition" in arg["type"] and "enumValues" in arg["type"]["definition"] and arg["type"]["definition"]["enumValues"] != None:
                        for enumValue in arg["type"]["definition"]["enumValues"]:
                            values.append(enumValue["name"])
                    parser["args"][arg["varName"]] = {
                        "name": arg["name"],
                        "description": "N/A" if arg["description"] == None else arg["description"],
                        "type": arg["type"]["name"] + ("[]" if "LIST" in arg["type"]["kind"] else ""),
                        "required": "required" if arg["required"] == True else "optional",
                        "requiredForOperation": arg.get("requiredForOperation", True),
                        "values": values
                    }
            except Exception as e:
                raise RuntimeError(
                    f"Failed to load generated model arguments for {operationName}"
                ) from e
            
            # Generate README for this operation
            # Extract the operation parts (e.g., "query.xdr.stories" -> "xdr stories")
            operation_parts = operationName.split(".")[1:]  # Remove the operation type prefix
            parserName = operationType + "_" + "_".join(operation_parts)
            operationPath = operationName
            operationCmd = operationType + " " + " ".join(operation_parts)
            readmeStr = f"""
## CATO-CLI - {operationPath}:
[Click here](https://api.catonetworks.com/documentation/#{operationType}-{operationName}) for documentation on this operation.

### Usage for {operationPath}:

```bash
catocli {operationCmd} -h
"""
            if "path" in parser:
                readmeStr += f"""
catocli {operationCmd} <json>

catocli {operationCmd} --json-file {operationName}.json
"""
                # Add realistic JSON example if available
                if "example" in parser and parser["example"]:
                    import json
                    example_json = json.dumps(parser["example"], separators=(',', ':'))
                    example_json_pretty = json.dumps(parser["example"], indent=4)
                    readmeStr += f"""
catocli {operationCmd} '{example_json}'

catocli {operationCmd} '{example_json_pretty}'
```
"""
                else:
                    # No generated example (e.g. no-arg operation) — still close the code fence
                    readmeStr += "```\n"

                # Note: GitHub links for advanced examples are now handled dynamically in the help system
                
                # Check for example file and insert its content before Operation Arguments
                example_file_path = f"examples/{operationPath}.md"
                try:
                    example_content = openFile(example_file_path)
                    
                    # Extract comments from the example file
                    comments = extract_comments_from_example_file(example_content)
                    
                    # Add comments as a summary section if any comments were found
                    comments_section = ""
                    if comments:
                        comments_section = "### Additional Examples\n"
                        for comment in comments:
                            # Remove the leading # and clean up the comment
                            clean_comment = comment.lstrip('# ').strip()
                            if clean_comment:  # Only add non-empty comments
                                comments_section += f"- {clean_comment}\n"
                        comments_section += "\n"
                    
                    # Add the example content with proper formatting
                    readmeStr += f"""
## Advanced Usage
{comments_section}{example_content}

"""
                except:
                    # If example file doesn't exist, continue without adding example content
                    pass
                
                # Add timeFrame examples if this operation has timeFrame parameter
                timeframe_examples = generate_timeframe_examples(parser.get("args", {}))
                if timeframe_examples:
                    readmeStr += timeframe_examples
                
                readmeStr += f"""
#### Operation Arguments for {operationPath} ####

"""
                if "args" in parser:
                    for argName in parser["args"]:
                        arg = parser["args"][argName]
                        arg_type = arg.get("type", "Unknown")
                        required_status = "required" if arg.get("required", False) and arg.get("requiredForOperation", True) else "optional"
                        description = arg.get("description", "No description available")
                        values_str = "Default Value: " + str(arg["values"]) if len(arg.get("values", [])) > 0 else ""
                        readmeStr += f'`{argName}` [{arg_type}] - ({required_status}) {description} {values_str}'.rstrip() + "\n"
                
                parserPath = "../catocli/parsers/"+parserName
                if not os.path.exists(parserPath):
                    os.makedirs(parserPath)
                with file_write_lock:
                    writeFile(parserPath+"/README.md",readmeStr)
            else:
                # Intermediate (non-leaf) node — close the usage code fence before writing
                readmeStr += "```\n"
                parserPath = "../catocli/parsers/"+parserName
                if not os.path.exists(parserPath):
                    os.makedirs(parserPath)
                with file_write_lock:
                    writeFile(parserPath+"/README.md",readmeStr)
                renderSubReadme(parser,operationType,operationPath)
    
    print("  - README files written successfully")

def getOfType(curType, ofType, parentParamPath, childOperations, parentFields, parentTypeName=None, operation_path=None):
    """Thread-safe version with recursion depth management"""
    if not hasattr(thread_local, 'depth'):
        thread_local.depth = 0
    
    if thread_local.depth > 100:  # Prevent deep recursion
        print(f"WARNING: Deep recursion detected in getOfType, truncating...")
        return ofType
    
    thread_local.depth += 1
    
    try:
        ofType["kind"].append(copy.deepcopy(curType["kind"]))
        curParamPath = "" if (parentParamPath == None) else parentParamPath + "___"
        
        if curType["ofType"] != None:
            ofType = getOfType(copy.deepcopy(curType["ofType"]), ofType, parentParamPath, childOperations, parentFields, parentTypeName, operation_path)
        else:
            ofType["name"] = curType["name"]
        
        parentFields = []
        if "definition" in ofType and "fields" in ofType["definition"] and ofType["definition"]["fields"]!=None:
            for fieldName in ofType["definition"]["fields"]:
                field = ofType["definition"]["fields"][fieldName]
                parentFields.append(field["name"])
        
        if "INPUT_OBJECT" in ofType["kind"]:
            ofType["indexType"] = "input_object"
            ofType["definition"] = copy.deepcopy(catoApiIntrospection["input_objects"][ofType["name"]])
            if ofType["definition"]["inputFields"] != None:
                # Pass fieldTypes from thread-local storage
                active_fieldTypes = thread_local.fieldTypes if hasattr(thread_local, 'fieldTypes') else None
                # Mark as input field processing - don't track types in fieldTypes for input objects
                ofType["definition"]["inputFields"] = getNestedFieldDefinitions(copy.deepcopy(ofType["definition"]["inputFields"]), curParamPath, childOperations, parentFields, ofType["name"], operation_path, active_fieldTypes, is_input_field=True)
        elif "UNION" in ofType["kind"]:
            ofType["indexType"] = "interface"
            ofType["definition"] = copy.deepcopy(catoApiIntrospection["unions"][ofType["name"]])
            if ofType["definition"]["possibleTypes"] != None:
                ofType["definition"]["possibleTypes"] = getNestedInterfaceDefinitions(copy.deepcopy(ofType["definition"]["possibleTypes"]), curParamPath, childOperations, parentFields, operation_path)
                # Strip out common fields from possibleTypes - Explorer lines 339-345
                if ofType["definition"].get("fields"):
                    # Fields might be a list or dict, handle both
                    fields_to_check = ofType["definition"]["fields"] if isinstance(ofType["definition"]["fields"], list) else ofType["definition"]["fields"].values()
                    for interfaceName in ofType["definition"]["possibleTypes"]:
                        possibleType = ofType["definition"]["possibleTypes"][interfaceName]
                        if possibleType.get("fields"):
                            for field in fields_to_check:
                                # Use field["name"] as key, not the nested path
                                if field["name"] in possibleType["fields"]:
                                    del possibleType["fields"][field["name"]]
        elif "OBJECT" in ofType["kind"]:
            ofType["indexType"] = "object"
            ofType["definition"] = copy.deepcopy(catoApiIntrospection["objects"][ofType["name"]])
            if ofType["definition"]["fields"] != None and childOperations!=None:
                ofType["definition"]["fields"] = checkForChildOperation(copy.deepcopy(ofType["definition"]["fields"]), childOperations)
                # Pass fieldTypes from thread-local storage
                active_fieldTypes = thread_local.fieldTypes if hasattr(thread_local, 'fieldTypes') else None
                # Output fields - track types in fieldTypes (is_input_field=False by default)
                ofType["definition"]["fields"] = getNestedFieldDefinitions(copy.deepcopy(ofType["definition"]["fields"]), curParamPath, childOperations, parentFields, ofType["name"], operation_path, active_fieldTypes, is_input_field=False)
            if ofType["definition"]["interfaces"] != None:
                ofType["definition"]["interfaces"] = getNestedInterfaceDefinitions(copy.deepcopy(ofType["definition"]["interfaces"]), curParamPath, childOperations, parentFields, operation_path)
        elif "INTERFACE" in ofType["kind"]:
            ofType["indexType"] = "interface"
            ofType["definition"] = copy.deepcopy(catoApiIntrospection["interfaces"][ofType["name"]])
            # Process fields first so they're converted to dict - Explorer line 360
            if ofType["definition"]["fields"] != None:
                # Pass fieldTypes from thread-local storage
                active_fieldTypes = thread_local.fieldTypes if hasattr(thread_local, 'fieldTypes') else None
                # Output fields - track types in fieldTypes (is_input_field=False by default)
                ofType["definition"]["fields"] = getNestedFieldDefinitions(copy.deepcopy(ofType["definition"]["fields"]), curParamPath, childOperations, parentFields, ofType["name"], operation_path, active_fieldTypes, is_input_field=False)
            # Then process possibleTypes - Explorer line 362
            if ofType["definition"]["possibleTypes"] != None:
                ofType["definition"]["possibleTypes"] = getNestedInterfaceDefinitions(copy.deepcopy(ofType["definition"]["possibleTypes"]), curParamPath, childOperations, parentFields, operation_path)
                # Strip out common fields from possibleTypes - Explorer lines 363-368
                if ofType["definition"].get("fields"):
                    for interfaceName in ofType["definition"]["possibleTypes"]:
                        possibleType = ofType["definition"]["possibleTypes"][interfaceName]
                        if possibleType.get("fields"):
                            for field in ofType["definition"]["fields"].values():
                                # Use field["name"] as key in possibleType fields
                                if field["name"] in possibleType["fields"]:
                                    del possibleType["fields"][field["name"]]
        elif "ENUM" in ofType["kind"]:
            ofType["indexType"] = "enum"
            ofType["definition"] = copy.deepcopy(catoApiIntrospection["enums"][ofType["name"]])
        
        return ofType
    finally:
        thread_local.depth -= 1

def should_exclude_field(field_name, field_type, operation_path, parent_path):
    """
    Determine if a field should be excluded from model generation for query.policy and mutation.policy operations.
    
    Excludes:
    - any field listed for the operation in the operationFieldExclusions config
      (clisettings.json), e.g. members from query.groups.groupList
    - access field from sections with EntityAccess type containing action field (enum: RBACAction)
    """
    # Config-driven exclusions (exact operation-path match, any nesting depth)
    if operation_path and field_name in operationFieldExclusions.get(operation_path, ()):
        return True

    # Only apply filtering to query.policy and mutation.policy operations
    if not operation_path or not (operation_path.startswith("query.policy") or operation_path.startswith("mutation.policy")):
        return False
    
    # Exclude access field from sections with EntityAccess type
    if (field_name == "access" and 
        field_type.get("name") == "EntityAccess" and
        parent_path and ("sections.access" in parent_path or 
                        parent_path.endswith(".access") and "section" in parent_path)):
        return True
    
    return False

def getNestedFieldDefinitions(fieldsAry, parentParamPath, childOperations, parentFields, parentTypeName=None, operation_path=None, fieldTypes=None, is_input_field=False):
    """Thread-safe version with field exclusion logic for policy operations
    
    Args:
        is_input_field: If True, this is processing input fields (arguments) and types should NOT be tracked in fieldTypes
                       Only output fields (return values) should be tracked for aliasing
    """
    newFieldsList = {}
    for field in fieldsAry:
        if isinstance(field, str):
            field = fieldsAry[field]
        curParamPath = field["name"] if (parentParamPath == None) else (parentParamPath.replace("___",".") + field["name"])
        # Explorer line 422: track field types for aliasing detection
        # CRITICAL: DO NOT track field types in fieldTypes - Explorer uses it differently
        # The Explorer populates fieldTypes but the aliasing should ONLY happen in fragments
        field["type"] = getOfType(field["type"], { "non_null": False, "kind": [], "name": None }, curParamPath, childOperations, parentFields, parentTypeName, operation_path)
        
        field["path"] = curParamPath
        field["id_str"] = curParamPath.replace(".","___")
        
        # Check if this field should be excluded from policy operations
        if should_exclude_field(field["name"], field["type"], operation_path, curParamPath):
            continue  # Skip this field
        
        if isinstance(field["type"]["kind"], list):
            field["required"] = True if field["type"]["kind"][0] == "NON_NULL" else False
        else:
            field["required"] = True if field["type"]["kind"] == "NON_NULL" else False
        
        if "SCALAR" in field["type"]["kind"] or "ENUM" in field["type"]["kind"]:
            field["varName"] = renderCamelCase(field["name"])
        else:
            field["varName"] = renderCamelCase(field["type"]["name"])

        field["responseStr"] = field["name"] + ":$" + field["varName"] + " "

        field["requestStr"] = "$" + field["varName"] + ":" + buildGqlTypeString(field["type"]["kind"], field["type"]["name"]) + " "
        
        if "args" in field:
            field["args"] = getNestedArgDefinitions(field["args"], field["name"], childOperations, parentFields)
        
        ## aliasLogic
        # if parentFields!=None and field["name"] in parentFields and "SCALAR" not in field["type"]["kind"]:
        #     if parentTypeName:
        #         field["alias"] = renderCamelCase(field["name"]+"."+parentTypeName)+": "+field["name"]
        #     else:
        #         field["alias"] = renderCamelCase(field["type"]["name"]+"."+field["name"])+": "+field["name"]

        if "records___fields" != field["id_str"]:
            newFieldsList[field["name"]] = field
    
    return newFieldsList

# Copy remaining functions from original catolib.py...
# (Including parseOperation, checkForChildOperation, getOperationArgs, etc.)
# For brevity, I'm showing the key threading-related changes

# renderCamelCase is imported from shared utilities

def send(api_key, query, variables={}, operationName=None, endpoint='https://api.catonetworks.com/api/v1/graphql2'):
    # Load settings to check if endpoint is a development server
    settings = loadJSON("../catocli/clisettings.json", __file__)
    developmentServers = settings.get("developmentServers", {})
    
    # Append ?with_undocumented=true if this is a development server
    url = endpoint
    if endpoint in developmentServers and developmentServers[endpoint]:
        url = endpoint + "?with_undocumented=true"
    
    headers = { 'x-api-key': api_key,'Content-Type':'application/json'}
    no_verify = ssl._create_unverified_context()
    request = urllib.request.Request(url=url,
        data=json.dumps(query).encode("ascii"), headers=headers)
    response = urllib.request.urlopen(request, context=no_verify, timeout=60)
    result_data = response.read()
    result = json.loads(result_data)
    if "errors" in result:
        logging.warning(f"API error: {result_data}")
        return False, result
    return True, result

# Include all the other necessary functions from the original file
# (generateExampleVariables, parseNestedArgFields, renderInputFieldVal, 
#  writeCliDriver, writeOperationParsers, writeReadmes, etc.)
# For space reasons, I'm not including them all here, but they should be copied over

def parseOperation(curOperation, childOperations, operation_path=None):
    if "operationArgs" not in curOperation:
        curOperation["operationArgs"] = {}
    curOperation["fieldTypes"] = {}
    # Store fieldTypes in thread-local storage so it can be accessed throughout parsing
    if not hasattr(thread_local, 'fieldTypes'):
        thread_local.fieldTypes = {}
    thread_local.fieldTypes = curOperation["fieldTypes"]
    
    curOfType = getOfType(curOperation["type"], { "non_null": False, "kind": [], "name": None }, None, childOperations, None, None, operation_path)
    curOperation["type"] = copy.deepcopy(curOfType)
    if curOfType["name"] in catoApiIntrospection["objects"]:
        curOperation["args"] = getNestedArgDefinitions(curOperation["args"], None, childOperations, None)
        curOperation["type"]["definition"] = copy.deepcopy(catoApiIntrospection["objects"][curOperation["type"]["name"]])
        if "fields" in curOperation["type"]["definition"] and curOperation["type"]["definition"]["fields"] != None:
            curOperation["type"]["definition"]["fields"] = checkForChildOperation(copy.deepcopy(curOperation["type"]["definition"]["fields"]), childOperations)
            # Output fields - track types in fieldTypes
            curOperation["type"]["definition"]["fields"] = copy.deepcopy(getNestedFieldDefinitions(curOperation["type"]["definition"]["fields"], None, childOperations, [], curOperation["type"]["name"], operation_path, curOperation["fieldTypes"], is_input_field=False))
        if "inputFields" in curOperation["type"]["definition"] and curOperation["type"]["definition"]["inputFields"] != None:
            parentFields = curOperation["type"]["definition"]["inputFields"].keys()
            # Input fields - don't track types in fieldTypes
            curOperation["type"]["definition"]["inputFields"] = copy.deepcopy(getNestedFieldDefinitions(curOperation["type"]["definition"]["inputFields"], None, childOperations, parentFields, curOperation["type"]["name"], operation_path, curOperation["fieldTypes"], is_input_field=True))
    return curOperation

def checkForChildOperation(fieldsAry, childOperations):
    newFieldList = {}
    subOperation = False
    # fieldsAry can be a list or dict depending on context
    fields_to_iterate = fieldsAry if isinstance(fieldsAry, list) else list(fieldsAry.values()) if isinstance(fieldsAry, dict) else []

    for i, field in enumerate(fields_to_iterate):
        field_name = field["name"] if isinstance(field, dict) else field
        if field_name in childOperations:
            # Keep the FIRST matching field (represents next path segment)
            if subOperation == False:
                subOperation = field
        if isinstance(fieldsAry, dict):
            newFieldList[field_name] = copy.deepcopy(field)
        else:
            newFieldList[field_name] = copy.deepcopy(field)
    if subOperation != False:
        newFieldList = {}
        subOperation_name = subOperation["name"] if isinstance(subOperation, dict) else subOperation
        newFieldList[subOperation_name] = subOperation
    return newFieldList

def getOperationArgs(curType, curOperation):
    """Complete implementation with thread-safe recursion management and type safety"""
    if not hasattr(thread_local, 'depth'):
        thread_local.depth = 0
    
    if thread_local.depth > 50:  # Prevent deep recursion
        return curOperation
    
    thread_local.depth += 1
    
    try:
        # Process operation arguments recursively
        for argName in curOperation.get("args", {}):
            arg = curOperation["args"][argName]
            if "definition" in arg["type"] and arg["type"]["definition"]:
                if "inputFields" in arg["type"]["definition"] and arg["type"]["definition"]["inputFields"]:
                    for inputFieldName in arg["type"]["definition"]["inputFields"]:
                        inputField = arg["type"]["definition"]["inputFields"][inputFieldName]
                        if "definition" in inputField["type"] and inputField["type"]["definition"]:
                            if "inputFields" in inputField["type"]["definition"] and inputField["type"]["definition"]["inputFields"]:
                                getOperationArgs(inputField["type"]["definition"], curOperation)
        
        return curOperation
    finally:
        thread_local.depth -= 1

# Local renderArgsAndFields wrapper removed - now using shared function directly


# Custom scalar examples follow the formats documented in introspection.json.
SCALAR_EXAMPLES = {
    "String": "string", "Int": 1, "Float": 1.5, "Boolean": True, "ID": "id",
    "TimeFrame": "last.P1D", "TimeZone": "America/New_York", "Time": "12:34:56",
    "DateTime": "2026-01-02T15:04:05Z", "Date": "2026-01-02",
    "IPSubnet": "192.0.2.0/24", "IPRange": "192.0.2.10-192.0.2.20",
    "NetworkBandwidth": 100, "ApplicationRisk": 3,
    "Secret": "replace-with-your-secret", "Upload": "path/to/file",
    "Map": {"key": "value"}, "IPAddress": "192.0.2.1",
    "IPAddressOrFqdn": "host.example.com", "NetworkSubnet": "192.0.2.0/24",
    "Domain": "example.com", "CustomDomain": "internal.example.com",
    "Fqdn": "host.example.com", "Vlan": 100, "SHA_256": "0" * 64,
    "Email": "user@example.com", "Phone": "+15053334070", "Port": 443,
    "Asn16": 64512, "Asn32": 65536, "Url": "https://example.com/",
    "MacAddress": "02:00:00:00:00:01", "HttpHeaderName": "X-Example",
    "HttpHeaderValue": "example", "Long": 1,
}


def _wrap_example_lists(value, type_info):
    for kind in reversed(type_info["kind"]):
        if kind == "LIST":
            value = [value]
    return value


def parseNestedArgFields(fieldObj):
    """Render input values recursively, preserving GraphQL list wrappers."""
    type_info = fieldObj["type"]
    if "SCALAR" in type_info["kind"] or "ENUM" in type_info["kind"]:
        return renderInputFieldVal(fieldObj)
    fields = type_info.get("definition", {}).get("inputFields") or {}
    value = {field["name"]: parseNestedArgFields(field) for field in fields.values()}
    return _wrap_example_lists(value, type_info)


def renderInputFieldVal(arg):
    """Render scalar formats and enum members from the declared input type."""
    type_info = arg["type"]
    if "ENUM" in type_info["kind"]:
        values = type_info.get("definition", {}).get("enumValues") or []
        active_values = [value for value in values if not value.get("isDeprecated")]
        value = (active_values or values)[0]["name"] if values else "ENUM_VALUE"
    else:
        value = copy.deepcopy(SCALAR_EXAMPLES.get(type_info["name"], "example_value"))
    if "SCALAR" in type_info["kind"] and "LIST" in type_info["kind"]:
        primitive_lists = {
            "String": ["string1", "string2"], "Int": [1, 2],
            "Float": [1.5, 2.5], "Boolean": [True, False], "ID": ["id1", "id2"],
        }
        if type_info["name"] in primitive_lists:
            value = primitive_lists[type_info["name"]]
            for _ in range(type_info["kind"].count("LIST") - 1):
                value = [value]
            return value
    return _wrap_example_lists(value, type_info)

def getNestedInterfaceDefinitions(possibleTypesAry, parentParamPath, childOperations, parentFields, operation_path=None):
    """Get nested interface definitions - returns expanded possibleTypes dict keyed by interface name"""
    # Explorer line 378: var curInterfaces = {};
    curInterfaces = {}
    
    # Handle both list (initial call) and dict (recursive call) formats
    if isinstance(possibleTypesAry, dict):
        # Already processed - just return it
        return possibleTypesAry
    
    # Process list of possibleTypes
    for possibleType in possibleTypesAry:
        if "OBJECT" in possibleType["kind"] and possibleType["name"] in catoApiIntrospection["objects"]:
            # Explorer line 381: curInterfaces[possibleType.name] = copy(catoApiIntrospection.objects[possibleType.name]);
            curInterfaces[possibleType["name"]] = copy.deepcopy(catoApiIntrospection["objects"][possibleType["name"]])
    
    # Explorer lines 384-390: process each interface
    for interfaceName in curInterfaces:
        curInterface = curInterfaces[interfaceName]
        curParamPath = ("" if parentParamPath is None else parentParamPath) + curInterface["name"] + "___"
        # Get fieldTypes from thread-local if available
        active_fieldTypes = thread_local.fieldTypes if hasattr(thread_local, 'fieldTypes') else None
        # Explorer line 386
        if curInterface.get("fields") and curInterface["name"] != "CatoEndpointUser":
            # Output fields - track types in fieldTypes
            curInterface["fields"] = getNestedFieldDefinitions(
                copy.deepcopy(curInterface["fields"]), 
                curParamPath, 
                childOperations, 
                parentFields, 
                curInterface["name"],
                operation_path,
                active_fieldTypes,
                is_input_field=False
            )
        # Explorer line 387-389: process inputFields, interfaces, possibleTypes recursively if they exist
        if curInterface.get("inputFields"):
            # Input fields - don't track types in fieldTypes
            curInterface["inputFields"] = getNestedFieldDefinitions(
                copy.deepcopy(curInterface["inputFields"]),
                curParamPath,
                childOperations,
                parentFields,
                curInterface["name"],
                operation_path,
                active_fieldTypes,
                is_input_field=True
            )
        if curInterface.get("interfaces"):
            curInterface["interfaces"] = getNestedInterfaceDefinitions(
                copy.deepcopy(curInterface["interfaces"]),
                parentParamPath,
                childOperations,
                parentFields,
                operation_path
            )
        if curInterface.get("possibleTypes"):
            curInterface["possibleTypes"] = getNestedInterfaceDefinitions(
                copy.deepcopy(curInterface["possibleTypes"]),
                parentParamPath,
                childOperations,
                parentFields,
                operation_path
            )
    return curInterfaces


# Helper functions needed for the above implementations
def getParserMapping(curParser, curPath, operationFullPath, operation):
    """Helper function to map parser operations - matches original catolib.py logic"""
    
    # Try to get example from variablesPayload first, then from payload files
    example = operation.get("variablesPayload", {})
    
    # If no variablesPayload, try to load from queryPayloads directory
    if not example:
        payload_file_path = f"../queryPayloads/{operationFullPath}.json"
        try:
            payload_data = loadJSON(payload_file_path)
            if "variables" in payload_data:
                example = payload_data["variables"]
        except Exception as e:
            # If payload file doesn't exist or has issues, use empty dict
            pass
    
    parserObj = {
        "path": operationFullPath,
        "args": {},
        "example": example
    }
    
    # Safely handle operations that might not have operationArgs yet
    operationArgs = operation.get("operationArgs", {})
    for argName in operationArgs:
        arg = operationArgs[argName]
        values = []
        if "definition" in arg["type"] and "enumValues" in arg["type"]["definition"] and arg["type"]["definition"]["enumValues"] != None:
            for enumValue in arg["type"]["definition"]["enumValues"]:
                values.append(enumValue["name"])
        parserObj["args"][arg["varName"]] = {
            "name": arg["name"],
            "description": "N/A" if arg["description"] == None else arg["description"],
            "type": arg["type"]["name"] + ("[]" if "LIST" in arg["type"]["kind"] else ""),
            "required": "required" if arg["required"] and arg.get("requiredForOperation", True) else "optional",
            "values": values
        }
    
    pAry = curPath.split(".")
    pathCount = len(curPath.split("."))
    
    if pAry[0] not in curParser:
        curParser[pAry[0]] = {}
    
    if pathCount == 2:
        curParser[pAry[0]][pAry[1]] = parserObj
    else:
        if pAry[1] not in curParser[pAry[0]]:
            curParser[pAry[0]][pAry[1]] = {}
        if pathCount == 3:
            curParser[pAry[0]][pAry[1]][pAry[2]] = parserObj
        else:
            if pAry[2] not in curParser[pAry[0]][pAry[1]]:
                curParser[pAry[0]][pAry[1]][pAry[2]] = {}
            if pathCount == 4:
                curParser[pAry[0]][pAry[1]][pAry[2]][pAry[3]] = parserObj
            else:
                if pAry[3] not in curParser[pAry[0]][pAry[1]][pAry[2]]:
                    curParser[pAry[0]][pAry[1]][pAry[2]][pAry[3]] = {}
                if pathCount == 5:
                    curParser[pAry[0]][pAry[1]][pAry[2]][pAry[3]][pAry[4]] = parserObj
                else:
                    if pAry[4] not in curParser[pAry[0]][pAry[1]][pAry[2]][pAry[3]]:
                        curParser[pAry[0]][pAry[1]][pAry[2]][pAry[3]][pAry[4]] = {}
                    if pathCount == 6:
                        curParser[pAry[0]][pAry[1]][pAry[2]][pAry[3]][pAry[4]][pAry[5]] = parserObj
    
    return curParser

def getOperationArgsForReadme(operationArgs):
    """Helper function to format operation arguments for README"""
    formattedArgs = {}
    for argName in operationArgs:
        arg = operationArgs[argName]
        formattedArgs[argName] = {
            "type": arg.get("type", {}).get("name", "Unknown"),
            "required": "required" if arg.get("required", False) and arg.get("requiredForOperation", True) else "optional",
            "description": arg.get("description", "No description available"),
            "values": []
        }
    return formattedArgs

def renderSubParser(subParser, parentParserPath):
    """Helper function to render sub-parsers with type safety"""
    if not isinstance(subParser, dict):
        return ""
        
    settings = loadJSON("../catocli/clisettings.json")
    csv_supported_operations = settings.get("queryOperationCsvOutput", {})

    # Generate list of subcommands for help message
    subcommand_list = list(subParser.keys()) if isinstance(subParser, dict) else []
    total_count = len(subcommand_list)
    display_count = min(10, total_count)
    
    # Build subcommands help text
    subcommands_lines = []
    for cmd in subcommand_list[:display_count]:
        desc = subParser[cmd].get('description', f'{cmd} operation') if isinstance(subParser[cmd], dict) else f'{cmd} operation'
        subcommands_lines.append(f"  {cmd:30} {desc}")
    subcommands_help_text = "\\n".join(subcommands_lines)
    
    # Create default help function for when no subcommand is provided
    usage_cmd = parentParserPath.replace('_', ' ')
    more_text = f"\\n  ... and {total_count - display_count} more" if total_count > display_count else ""
    
    cliDriverStr = f"""
    def _show_{parentParserPath}_help(args, configuration=None):
        \"\"\"Show help when {parentParserPath} is called without subcommand\"\"\"
        print("\\ncatocli {usage_cmd} <subcommand> [options]")
        print("\\nAvailable subcommands:")
        print("{subcommands_help_text}{more_text}")
        print("\\nFor help on a specific subcommand:")
        print("  catocli {usage_cmd} <subcommand> -h")
        return None

    {parentParserPath}_subparsers = {parentParserPath}_parser.add_subparsers()
    {parentParserPath}_parser.set_defaults(func=_show_{parentParserPath}_help)
"""
    for subOperationName in subParser:
        subOperation = subParser[subOperationName]
        
        # Ensure subOperation is a dictionary
        if not isinstance(subOperation, dict):
            continue
            
        subParserPath = parentParserPath.replace(".","_")+"_"+subOperationName
        cliDriverStr += f"""
    {subParserPath}_parser = {parentParserPath}_subparsers.add_parser('{subOperationName}', 
            help='{subOperationName}() {parentParserPath.split('_')[-1]} operation', 
            usage=get_help("{subParserPath}"))
"""
        if isinstance(subOperation, dict) and "path" in subOperation:
            command = parentParserPath.replace("_"," ")+" "+subOperationName
            operation_path = subOperation.get("path", "")
            operation_path_csv = subParserPath.replace("_", ".")
            supports_csv = operation_path_csv in csv_supported_operations
            cliDriverStr += f"""
    {subParserPath}_parser.add_argument('json', nargs='?', default='{{}}', help='Variables in JSON format (defaults to empty object if not provided).')
    {subParserPath}_parser.add_argument('--json-file', help='Path to a file containing JSON input variables.')
    {subParserPath}_parser.add_argument('-accountID', help='The cato account ID to use for this operation. Overrides the account_id value in the profile setting.  This is use for reseller and MSP accounts to run queries against cato sub accounts from the parent account.')
    {subParserPath}_parser.add_argument('-t', const=True, default=False, nargs='?', help='Print GraphQL query without sending API call')
    {subParserPath}_parser.add_argument('-v', const=True, default=False, nargs='?', help='Verbose output')
    {subParserPath}_parser.add_argument('-p', const=True, default=False, nargs='?', help='Pretty print')
    {subParserPath}_parser.add_argument('-n', '--stream-events', dest='stream_events', help='Send events over network to host:port TCP')
    {subParserPath}_parser.add_argument('-z', '--sentinel', dest='sentinel', help='Send events to Sentinel customerid:sharedkey')
    {subParserPath}_parser.add_argument('-H', '--header', action='append', dest='headers', help='Add custom headers in "Key: Value" format. Can be used multiple times.')
    {subParserPath}_parser.add_argument('--headers-file', dest='headers_file', help='Load headers from a file. Each line should contain a header in "Key: Value" format.')
    {subParserPath}_parser.add_argument('--endpoint', dest='endpoint', help='Override the API endpoint from the profile. Requires --api-token and --accountID to be provided.')
    {subParserPath}_parser.add_argument('--api-token', dest='api_token', help='Override the API token from the profile. Requires --endpoint and --accountID to be provided.')
    {subParserPath}_parser.add_argument('--accountID', dest='accountID_override', help='Override the account ID from the profile. Can be used alone or with --endpoint and --api-token.')
    {subParserPath}_parser.add_argument('--trace-id', dest='trace_id', action='store_true', help='Enable tracing and print the trace ID from the response')
    {subParserPath}_parser.set_defaults(func=createRequest,operation_name='{operation_path}')
"""
            # Add -f flag for CSV-supported operations
            if supports_csv:
                cliDriverStr += f"""
    {subParserPath}_parser.add_argument('-f', '--format', choices=['json', 'csv'], default='json', help='Output format (default: json)')
    {subParserPath}_parser.add_argument('--csv-filename', dest='csv_filename', help='Override CSV file name (default: accountmetrics.csv)')
    {subParserPath}_parser.add_argument('--append-timestamp', dest='append_timestamp', action='store_true', help='Append timestamp to the CSV file name')
"""

        else:
            cliDriverStr += renderSubParser(subOperation,subParserPath)
    return cliDriverStr

def renderSubReadme(subParser, operationType, parentOperationPath):
    """Helper function to render sub-README files with type safety"""
    # Ensure subParser is a dictionary before processing
    if not isinstance(subParser, dict):
        return
        
    for subOperationName in subParser:
        subOperation = subParser[subOperationName]
        
        # Ensure subOperation is a dictionary before processing
        if not isinstance(subOperation, dict):
            continue
            
        subOperationPath = parentOperationPath+"."+subOperationName
        subOperationCmd = parentOperationPath.replace("."," ")+" "+subOperationName
        parserPath = "../catocli/parsers/"+subOperationPath.replace(".","_")
        readmeStr = f"""
## CATO-CLI - {parentOperationPath}.{subOperationName}:
[Click here](https://api.catonetworks.com/documentation/#{operationType}-{subOperationName}) for documentation on this operation.

### Usage for {subOperationPath}:

```bash
catocli {subOperationCmd} -h
"""
        if isinstance(subOperation, dict) and "path" in subOperation:
            readmeStr += f"""
catocli {subOperationCmd} <json>

catocli {subOperationCmd} --json-file {subOperationName}.json

"""

        # Add realistic JSON example if available
        if "example" in subParser and subParser["example"]:
            import json
            example_json = json.dumps(subParser["example"], separators=(',', ':'))
            example_json_pretty = json.dumps(subParser["example"], indent=4)
            readmeStr += f"""
catocli {subOperationCmd} '{example_json}'

catocli {subOperationCmd} '{example_json_pretty}'
```
"""
            # Note: GitHub links for advanced examples are now handled dynamically in the help system            
            # Check for example file and insert its content before Operation Arguments
            example_file_path = f"examples/{subOperationPath}.md"
            try:
                example_content = openFile(example_file_path)
                
                # Extract comments from the example file
                comments = extract_comments_from_example_file(example_content)
                
                # Add comments as a summary section if any comments were found
                comments_section = ""
                if comments:
                    comments_section = "### Additional Examples\n"
                    for comment in comments:
                        # Remove the leading # and clean up the comment
                        clean_comment = comment.lstrip('# ').strip()
                        if clean_comment:  # Only add non-empty comments
                            comments_section += f"- {clean_comment}\n"
                    comments_section += "\n"
                
                # Add the example content with proper formatting
                readmeStr += f"""
## Advanced Usage
{comments_section}{example_content}

"""
            except:
                # If example file doesn't exist, continue without adding example content
                pass
        else:
            # No generated example (e.g. no-arg operation) — still close the code fence
            readmeStr += "```\n"

        if not os.path.exists(parserPath):
            os.makedirs(parserPath)
        with file_write_lock:
            writeFile(parserPath+"/README.md", readmeStr)
        
        # Only recurse if subOperation is a dict and doesn't have a "path" key
        if isinstance(subOperation, dict) and "path" not in subOperation:
            renderSubReadme(subOperation, operationType, subOperationPath)

def generateRequiredInputValue(arg_data):
    """Generate the smallest structurally valid value for a required argument."""
    arg_type = arg_data.get("type", {})
    kind = arg_type.get("kind", [])
    kinds = kind if isinstance(kind, list) else [kind]

    if "SCALAR" in kinds or "ENUM" in kinds:
        return renderInputFieldVal(arg_data)

    definition = arg_type.get("definition", {})
    input_fields = definition.get("inputFields") or {}
    value = {}
    for input_field in input_fields.values():
        if input_field.get("required", False):
            field_name = input_field.get("name")
            if field_name:
                value[field_name] = generateRequiredInputValue(input_field)

    return [value] if "LIST" in kinds else value


def writePayloadsJson(schema):
    """Write payloads_generated.json with required arguments for each query operation"""
    import json
    
    # Load payloads settings for configuration
    payloads_settings_path = "../tests/payloads_settings.json"
    payloads_settings = {}
    try:
        payloads_settings = loadJSON(payloads_settings_path, __file__)
    except Exception as e:
        print(f"  - Warning: Could not load payloads_settings.json: {e}")
        payloads_settings = {"ignoreOperations": {}, "defaultValues": {}}
    
    ignore_operations = payloads_settings.get("ignoreOperations", {})
    default_values = payloads_settings.get("defaultValues", {})
    override_operations = payloads_settings.get("overrideOperationPayload", {})
    
    payloads = {}
    operation_count = 0
    
    # Only process query operations
    for operation_name in sorted(schema.get("query", {}).keys()):
        # NOTE: We no longer skip operations in ignore_operations here
        # They will still be generated but the test runner will skip them
        
        # If operation has override payload defined, add it with empty object
        # The actual payload will be used from payloads_settings.json at test time
        if operation_name in override_operations:
            payloads[operation_name] = {}
            operation_count += 1
            continue
        
        operation = schema["query"][operation_name]
        
        # Load the model file to get operationArgs and variablesPayload
        model_file_path = f"../models/{operation_name}.json"
        try:
            model_data = loadJSON(model_file_path, __file__)
            
            # Extract ONLY required arguments (excluding accountID which is handled by CLI)
            required_args = {}
            if "operationArgs" in model_data:
                for arg_name, arg_data in model_data["operationArgs"].items():
                    # Skip accountID as it's provided by CLI configuration
                    if arg_name.lower() in ["accountid", "account_id"]:
                        continue
                    
                    # Only include required arguments
                    if arg_data.get("required", False) and arg_data.get("requiredForOperation", True):
                        # Get the actual argument name (not the varName)
                        arg_real_name = arg_data.get("name", arg_name)
                        
                        # Check if there's a configured default value in payloads_settings.json
                        if arg_real_name in default_values:
                            required_args[arg_name] = default_values[arg_real_name]
                        else:
                            required_args[arg_name] = generateRequiredInputValue(arg_data)
            
            payloads[operation_name] = required_args
            operation_count += 1
        
        except Exception as e:
            # If model file doesn't exist or has issues, skip this operation
            print(f"  - Warning: Could not load model for {operation_name}: {e}")
            continue
    
    # Write to tests/payloads_generated.json
    output_path = "../tests/payloads_generated.json"
    with file_write_lock:
        writeFile(output_path, json.dumps(payloads, indent=4, sort_keys=True))
    
    print(f"  - Generated payloads_generated.json with {operation_count} query operations")

# Harness run 20261122T033515Z-v22-c057

- Task: refresh
- Variant: v22-dax-calc-columns
- Data tag: data-10m-v1
- Targets: F64-NE-api
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"}
- Notebook run: 78ff0158-75b9-4e9b-8fe5-9395a71a4c4c
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: Py4JJavaError: An error occurred while calling z:mssparkutils.credentials.getToken.
: java.io.IOException: 400 {"code":"USER_PBI_DEPENDENCYUSERERROR_NONRETRIABLE","subCode":0,"message":"Internal error USER_PBI_DEPENDENCYUSERERROR_NONRETRIABLE.","timeStamp":"2026-11-22T04:03:57.5612716Z","httpStatusCode":400,"hresult":-2147467259,"details":[{"code":"RootActivityId","message":"563ce37f-c8b2-4c5a-ad48-788effe41919"}],"exceptionCategory":1} [BEGIN_IMPULSE_EXCEPTION] [ImpulseErrorCode:Spark_User_TM_USER_PBI_DEPENDENCYUSERERROR_NONRETRIABLE] [TSGCode:] [Retriable:false] [END_IMPULSE_EXCEPTION]
	at com.microsoft.azure.trident.tokenlibrary.TokenLibrary.$anonfun$getAccessToken$2(TokenLibrary.scala:942)
	at com.microsoft.azure.trident.tokenlibrary.util.StructuredLogger$StructuredLoggerInstance.logTimedOperation(StructuredLogger.scala:167)
	at com.microsoft.azure.trident.tokenlibrary.TokenLibrary.getAccessToken(TokenLibrary.scala:872)
	at com.microsoft.azure.trident.tokenlibrary.TokenLibrary.$anonfun$getAccessToken$1(TokenLibrary.scala:850)
	at com.microsoft.azure.trident.tokenlibrary.util.StructuredLogger$StructuredLoggerInstance.logTimedOperation(StructuredLogger.scala:193)
	at com.microsoft.azure.trident.tokenlibrary.TokenLibrary.getAccessToken(TokenLibrary.scala:824)
	at com.microsoft.azure.trident.tokenlibrary.TokenLibrary$.getAccessToken(TokenLibrary.scala:1925)
	at mssparkutils.credentials$.getToken(credentials.scala:41)
	at mssparkutils.credentials.getToken(credentials.scala)
	at java.base/jdk.internal.reflect.NativeMethodAccessorImpl.invoke0(Native Method)
	at java.base/jdk.internal.reflect.NativeMethodAccessorImpl.invoke(NativeMethodAccessorImpl.java:75)
	at java.base/jdk.internal.reflect.DelegatingMethodAccessorImpl.invoke(DelegatingMethodAccessorImpl.java:52)
	at java.base/java.lang.reflect.Method.invoke(Method.java:580)
	at py4j.reflection.MethodInvoker.invoke(MethodInvoker.java:244)
	at py4j.reflection.ReflectionEngine.invoke(ReflectionEngine.java:374)
	at py4j.Gateway.invoke(Gateway.java:282)
	at py4j.commands.AbstractCommand.invokeMethod(AbstractCommand.java:132)
	at py4j.commands.CallCommand.execute(CallCommand.java:79)
	at py4j.GatewayConnection.run(GatewayConnection.java:240)
	at java.base/java.lang.Thread.run(Thread.java:1583)


^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/trusted-service-user/cluster-env/trident_env/lib/python3.13/site-packages/sempy/_utils/_log.py", line 370, in log_decorator_wrapper
    result = func(*args, **kwargs)
  File "/home/trusted-service-user/cluster-env/trident_env/lib/python3.13/site-packages/sempy_labs/_kusto.py", line 62, in query_kusto
    headers = _get_kusto_headers(cluster_uri=cluster_uri)
  File "/home/trusted-service-user/cluster-env/trident_env/lib/python3.13/site-packages/sempy_labs/_kusto.py", line 17, in _get_kusto_headers
    token = notebookutils.credentials.getToken(cluster_uri)
  File "/home/trusted-service-user/cluster-env/trident_env/lib/python3.13/site-packages/notebookutils/credentials.py", line 29, in getToken
    return creds.get_token(audience)
           ~~~~~~~~~~~~~~~^^^^^^^^^^
  File "/home/trusted-service-user/cluster-env/trident_env/lib/python3.13/site-packages/notebookutils/mssparkutils/handlers/CredsHandler.py", line 22, in get_token
    return self.creds.getToken(audience, name)
           ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/home/trusted-service-user/cluster-env/trident_env/lib/python3.13/site-packages/py4j/java_gateway.py", line 1362, in __call__
    return_value = get_return_value(
        answer, self.gateway_client, self.target_id, self.name)
  File "/opt/spark/python/lib/pyspark.zip/pyspark/errors/exceptions/captured.py", line 263, in deco
    return f(*a, **kw)
  File "/home/trusted-service-user/cluster-env/trident_env/lib/python3.13/site-packages/py4j/protocol.py", line 327, in get_return_value
    raise Py4JJavaError(
        "An error occurred while calling {0}{1}{2}.\n".
        format(target_id, ".", name), value)
py4j.protocol.Py4JJavaError: An error occurred while calling z:mssparkutils.credentials.getToken.
: java.io.IOException: 400 {"code":"USER_PBI_DEPENDENCYUSERERROR_NONRETRIABLE","subCode":0,"message":"Internal error USER_PBI_DEPENDENCYUSERERROR_NONRETRIABLE.","timeStamp":"2026-11-22T04:03:57.5612716Z","httpStatusCode":400,"hresult":-2147467259,"details":[{"code":"RootActivityId","message":"563ce37f-c8b2-4c5a-ad48-788effe41919"}],"exceptionCategory":1} [BEGIN_IMPULSE_EXCEPTION] [ImpulseErrorCode:Spark_User_TM_USER_PBI_DEPENDENCYUSERERROR_NONRETRIABLE] [TSGCode:] [Retriable:false] [END_IMPULSE_EXCEPTION]
	at com.microsoft.azure.trident.tokenlibrary.TokenLibrary.$anonfun$getAccessToken$2(TokenLibrary.scala:942)
	at com.microsoft.azure.trident.tokenlibrary.util.StructuredLogger$StructuredLoggerInstance.logTimedOperation(StructuredLogger.scala:167)
	at com.microsoft.azure.trident.tokenlibrary.TokenLibrary.getAccessToken(TokenLibrary.scala:872)
	at com.microsoft.azure.trident.tokenlibrary.TokenLibrary.$anonfun$getAccessToken$1(TokenLibrary.scala:850)
	at com.microsoft.azure.trident.tokenlibrary.util.StructuredLogger$StructuredLoggerInstance.logTimedOperation(StructuredLogger.scala:193)
	at com.microsoft.azure.trident.tokenlibrary.TokenLibrary.getAccessToken(TokenLibrary.scala:824)
	at com.microsoft.azure.trident.tokenlibrary.TokenLibrary$.getAccessToken(TokenLibrary.scala:1925)
	at mssparkutils.credentials$.getToken(credentials.scala:41)
	at mssparkutils.credentials.getToken(credentials.scala)
	at java.base/jdk.internal.reflect.NativeMethodAccessorImpl.invoke0(Native Method)
	at java.base/jdk.internal.reflect.NativeMethodAccessorImpl.invoke(NativeMethodAccessorImpl.java:75)
	at java.base/jdk.internal.reflect.DelegatingMethodAccessorImpl.invoke(DelegatingMethodAccessorImpl.java:52)
	at java.base/java.lang.reflect.Method.invoke(Method.java:580)
	at py4j.reflection.MethodInvoker.invoke(MethodInvoker.java:244)
	at py4j.reflection.ReflectionEngine.invoke(ReflectionEngine.java:374)
	at py4j.Gateway.invoke(Gateway.java:282)
	at py4j.commands.AbstractCommand.invokeMethod(AbstractCommand.java:132)
	at py4j.commands.CallCommand.execute(CallCommand.java:79)
	at py4j.GatewayConnection.run(GatewayConnection.java:240)
	at java.base/java.lang.Thread.run(Thread.java:1583)


```

## Log

```
2026-11-22T03:37:51Z run 20261122T033515Z-v22-c057: variant=v22-dax-calc-columns data_tag=data-10m-v1 source_type=csv targets=['F64-NE-api'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b", "deploy": "3da515cabe58b53b303bcc7f0415e6f1f028fa69"} pipeline_run=c0575506-c879-43df-810f-916252c4a388
2026-11-22T03:37:54Z F64-NE-api: not connected to Git; the model there was deployed by the driver (Pro) or by hand
2026-11-22T03:38:29Z F64-NE-api: updated v22-dax-calc-columns from GitHub 3da515c with DataTag data-10m-v1, SourceType csv (12 files)
2026-11-22T03:40:00Z F64-NE-api: v22-dax-calc-columns is 8713625c-fd40-471b-aaf2-6154fb1bc18f, DataTag reads back data-10m-v1, SourceType csv
2026-11-22T03:40:00Z F64-NE-api: data sources set up (GitHub anonymous)
2026-11-22T03:40:42Z F64-NE-api: model size in memory before the refresh: 1036.9 MB
2026-11-22T03:40:42Z F64-NE-api: refresh started, request 26f3dab6-0aa9-481b-a2bf-8b47a6b17c30
2026-11-22T04:03:56Z F64-NE-api: refresh refreshed (Completed) 
2026-11-22T04:03:56Z F64-NE-api: monitoring database Monitoring KQL database
2026-11-22T04:03:57Z STOPPED: Py4JJavaError: An error occurred while calling z:mssparkutils.credentials.getToken.
: java.io.IOException: 400 {"code":"USER_PBI_DEPENDENCYUSERERROR_NONRETRIABLE","subCode":0,"message":"Internal error USER_PBI_DEPENDENCYUSERERROR_NONRETRIABLE.","timeStamp":"2026-11-22T04:03:57.5612716Z","httpStatusCode":400,"hresult":-2147467259,"details":[{"code":"RootActivityId","message":"563ce37f-c8b2-4c5a-ad48-788effe41919"}],"exceptionCategory":1} [BEGIN_IMPULSE_EXCEPTION] [ImpulseErrorCode:Spark_User_TM_USER_PBI_DEPENDE
```

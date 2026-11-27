# Harness run 20261121T031748Z-v99n-52ac

- Task: refresh
- Variant: v99n-text-staging
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 632a9538-89ad-4dad-9da1-7fdcd83df874
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: OperationException: The '<eupi>BA61E25D-4BF0-460D-AE8F-4D68A438780C</eupi>' session ID cannot be found. Either the session does not exist or it has already expired.

Technical Details:
RootActivityId: acde14d7-d69d-4f68-8c0e-41100befca6e
Date (UTC): 11/21/2026 5:04:22 AM

   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.SendExecuteAndReadResponse(ImpactDetailCollection impacts, Boolean expectEmptyResults, Boolean throwIfError)
   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.Delete(IMajorObject obj, ImpactDetailCollection impact, Boolean ignoreFailures)
   at Microsoft.AnalysisServices.Core.Server.Delete(IMajorObject obj, ImpactDetailCollection impactResult, Boolean ignoreFailures)
   at Microsoft.AnalysisServices.MajorObject.DropPrivate(DropOptions options, XmlaWarningCollection warnings, ImpactDetailCollection impactResult, Boolean analyzeImpactOnly)
   at Microsoft.AnalysisServices.MajorObject.Drop(DropOptions options)
   at Microsoft.Fabric.SemanticLink.TraceCollector.Drop()
   at System.RuntimeMethodHandle.InvokeMethod(Object target, Void** arguments, Signature sig, Boolean isConstructor)
   at System.Reflection.MethodBaseInvoker.InvokeWithNoArgs(Object obj, BindingFlags invokeAttr)

Traceback (most recent call last):
  File "/tmp/ipykernel_5673/2204750870.py", line 80, in <module>
    ref, logs = traced_refresh(cap, dataset_id)
                ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
  File "/tmp/ipykernel_5673/3657604205.py", line 169, in traced_refresh
    with trace:
         ^^^^^
  File "/home/trusted-service-user/cluster-env/trident_env/lib/python3.13/site-packages/sempy/fabric/_trace/_trace.py", line 67, in __exit__
    self.drop()
    ~~~~~~~~~^^
  File "/home/trusted-service-user/cluster-env/trident_env/lib/python3.13/site-packages/sempy/fabric/_trace/_trace.py", line 232, in drop
    self._trace_collector.Drop()
    ~~~~~~~~~~~~~~~~~~~~~~~~~~^^
Microsoft.AnalysisServices.OperationException: The '<eupi>BA61E25D-4BF0-460D-AE8F-4D68A438780C</eupi>' session ID cannot be found. Either the session does not exist or it has already expired.

Technical Details:
RootActivityId: acde14d7-d69d-4f68-8c0e-41100befca6e
Date (UTC): 11/21/2026 5:04:22 AM

   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.SendExecuteAndReadResponse(ImpactDetailCollection impacts, Boolean expectEmptyResults, Boolean throwIfError)
   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.Delete(IMajorObject obj, ImpactDetailCollection impact, Boolean ignoreFailures)
   at Microsoft.AnalysisServices.Core.Server.Delete(IMajorObject obj, ImpactDetailCollection impactResult, Boolean ignoreFailures)
   at Microsoft.AnalysisServices.MajorObject.DropPrivate(DropOptions options, XmlaWarningCollection warnings, ImpactDetailCollection impactResult, Boolean analyzeImpactOnly)
   at Microsoft.AnalysisServices.MajorObject.Drop(DropOptions options)
   at Microsoft.Fabric.SemanticLink.TraceCollector.Drop()
   at System.RuntimeMethodHandle.InvokeMethod(Object target, Void** arguments, Signature sig, Boolean isConstructor)
   at System.Reflection.MethodBaseInvoker.InvokeWithNoArgs(Object obj, BindingFlags invokeAttr)

```

## Log

```
2026-11-21T03:20:08Z run 20261121T031748Z-v99n-52ac: variant=v99n-text-staging data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T03:20:20Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T03:20:24Z PPU: v99n-text-staging is b50ca483-f3ad-48d4-bf77-74585e534ddb, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T03:20:53Z PPU: model size in memory before the refresh: 90.7 MB
2026-11-21T03:20:56Z PPU: trace started (full)
2026-11-21T03:20:56Z PPU: refresh started, request 092ebfd9-2e39-4162-a6fd-3196ad86a17b
2026-11-21T05:03:51Z PPU: refresh refreshed (Completed) 
2026-11-21T05:04:22Z STOPPED: OperationException: The '<eupi>BA61E25D-4BF0-460D-AE8F-4D68A438780C</eupi>' session ID cannot be found. Either the session does not exist or it has already expired.

Technical Details:
RootActivityId: acde14d7-d69d-4f68-8c0e-41100befca6e
Date (UTC): 11/21/2026 5:04:22 AM

   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.SendExecuteAndReadResponse(ImpactDetailCollection impacts, Boolean expectEmptyResults, Boolean throwIfError)
   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.Delete(IMajorObj
```

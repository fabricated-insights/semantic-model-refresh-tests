# Harness run 20261121T124737Z-v99n-52ac

- Task: refresh
- Variant: v99n-text-staging
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: aeb7cefd-eb0b-4113-9a92-6541cde5f1f6
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: OperationException: The '<eupi>4418000C-9BD6-4130-8551-BE3F11CD9462</eupi>' session ID cannot be found. Either the session does not exist or it has already expired.

Technical Details:
RootActivityId: d99dd775-5417-4ebe-b437-7e4a76ce9765
Date (UTC): 11/21/2026 2:36:36 PM

   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.SendExecuteAndReadResponse(ImpactDetailCollection impacts, Boolean expectEmptyResults, Boolean throwIfError)
   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.Delete(IMajorObject obj, ImpactDetailCollection impact, Boolean ignoreFailures)
   at Microsoft.AnalysisServices.Core.Server.Delete(IMajorObject obj, ImpactDetailCollection impactResult, Boolean ignoreFailures)
   at Microsoft.AnalysisServices.MajorObject.DropPrivate(DropOptions options, XmlaWarningCollection warnings, ImpactDetailCollection impactResult, Boolean analyzeImpactOnly)
   at Microsoft.AnalysisServices.MajorObject.Drop(DropOptions options)
   at Microsoft.Fabric.SemanticLink.TraceCollector.Drop()
   at System.RuntimeMethodHandle.InvokeMethod(Object target, Void** arguments, Signature sig, Boolean isConstructor)
   at System.Reflection.MethodBaseInvoker.InvokeWithNoArgs(Object obj, BindingFlags invokeAttr)

Traceback (most recent call last):
  File "/tmp/ipykernel_6996/2204750870.py", line 80, in <module>
    ref, logs = traced_refresh(cap, dataset_id)
                ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
  File "/tmp/ipykernel_6996/3657604205.py", line 169, in traced_refresh
    with trace:
         ^^^^^
  File "/home/trusted-service-user/cluster-env/trident_env/lib/python3.13/site-packages/sempy/fabric/_trace/_trace.py", line 67, in __exit__
    self.drop()
    ~~~~~~~~~^^
  File "/home/trusted-service-user/cluster-env/trident_env/lib/python3.13/site-packages/sempy/fabric/_trace/_trace.py", line 232, in drop
    self._trace_collector.Drop()
    ~~~~~~~~~~~~~~~~~~~~~~~~~~^^
Microsoft.AnalysisServices.OperationException: The '<eupi>4418000C-9BD6-4130-8551-BE3F11CD9462</eupi>' session ID cannot be found. Either the session does not exist or it has already expired.

Technical Details:
RootActivityId: d99dd775-5417-4ebe-b437-7e4a76ce9765
Date (UTC): 11/21/2026 2:36:36 PM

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
2026-11-21T12:49:51Z run 20261121T124737Z-v99n-52ac: variant=v99n-text-staging data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T12:50:00Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T12:50:14Z PPU: v99n-text-staging is b50ca483-f3ad-48d4-bf77-74585e534ddb, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T12:50:36Z PPU: model size in memory before the refresh: 875.7 MB
2026-11-21T12:50:39Z PPU: trace started (full)
2026-11-21T12:50:40Z PPU: refresh started, request 9f4c639d-f8f7-4105-9f1e-175c80913690
2026-11-21T14:36:05Z PPU: refresh refreshed (Completed) 
2026-11-21T14:36:36Z STOPPED: OperationException: The '<eupi>4418000C-9BD6-4130-8551-BE3F11CD9462</eupi>' session ID cannot be found. Either the session does not exist or it has already expired.

Technical Details:
RootActivityId: d99dd775-5417-4ebe-b437-7e4a76ce9765
Date (UTC): 11/21/2026 2:36:36 PM

   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.SendExecuteAndReadResponse(ImpactDetailCollection impacts, Boolean expectEmptyResults, Boolean throwIfError)
   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.Delete(IMajorObj
```
